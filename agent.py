import os 
import json

class Agent:
    def __init__(self):
        self.setups_tools()
        self.messages = [
            {"role": "system", "content": "You are a helpful assistant that provides clear, consistent, and reliable responses."}
        ]

    def setups_tools(self): 
        self.tools = [
            {
                "type": "function",
                "name": "list_files_in_dir",
                "description": "Lists the files in a specified directory (defaults to the current directory if none is provided)",
                "parameters":{
                    "type": "object",
                    "properties":{
                        "directory":{
                            "type": "string",
                            "description": "Optional directory path to list. Defaults to the current directory if not specified."
                        }
                    },
                    "required":[]
                }
            },
            {
                "type": "function",
                "name": "read_file",
                "description": "Reads and returns the contents of a file at a specified path.",
                "parameters":{
                    "type": "object",
                    "properties":{
                        "path":{
                            "type": "string",
                            "description": "The path of the file to read."
                        }
                    },
                    "required":["path"]
                }
            },
            {
                "type": "function",
                "name": "edit_file",
                "description": "Edits a file by replacing prev_text with new_text. Creates the file if it does not already exist.",
                "parameters":{
                    "type": "object",
                    "properties":{
                        "path":{
                            "type": "string",
                            "description": "The path of the file to edit."
                        },
                        "prev_text":{
                            "type": "string",
                            "description": "The text to search for and replace. Can be empty when creating a new file."
                        },
                        "new_text":{
                            "type": "string",
                            "description": "The text that will replace the specified prev_text, or serve as the content of a new file if it does not exist."
                        }
                    },
                    "required":["path", "new_text"]
                }
            }
        ]
    def read_file(self, path):
        print(" Called tool: read_file")
        try:
            with open(path, encoding="utf-8") as f:
                return f.read()
        except Exception as e:
            err = f"Erro to read the file {e}"
            print(err) 
            return err
    
    def edit_file(self, path, prev_text, new_text):
        print(" Called tool: edit_file")
        try:
            existed = os.path.exists(path)
            if existed and prev_text:
                content = self.read_file(path)

                if prev_text not in content:
                    return f"Text {prev_text} is not in the file"
                
                content = content.replace(prev_text,new_text)
            else:
                dir_name = os.path.dirname(path)
                if dir_name:
                    os.makedirs(dir_name, exist_ok=True)
                content = new_text
            
            with open(path, "w", encoding="utf-8") as f:
                f.write(content)

            action = "edited" if existed and prev_text else "created"
            return f"The file {path} {action} successfully"
        except Exception as e:
            err = f"Error in creating or editing the file {path}"
            print(err)
            return err

    def list_files_in_dir(self, directory='.'):
        print(" Tool was called: list_files_in_dir")
        try:
            files = os.listdir(directory)
            return {"files": files}
        except Exception as e: 
            return {"error": str(e)}
        
    def process_response(self, response):

        self.messages += response.output

        for output in response.output:
            if output.type == "function_call":
                fn_name = output.name
                args = json.loads(output.arguments)

                print(f"The model considers to call the tool {fn_name}")
                print(f"Arguments: {args}")

                if fn_name == 'list_files_in_dir':
                    result = self.list_files_in_dir(**args)
                elif fn_name == 'read_file':
                    result = self.read_file(**args)
                elif fn_name == 'edit_file':
                    result = self.edit_file(**args)

                self.messages.append({
                    "type": "function_call_output",
                    "call_id": output.call_id,
                    "output": json.dumps({
                            "files": result
                    })   
                })

                return True 

            elif output.type == "message":
                reply = "\n" .join(part.text for part in output.content)
                print(f"Assistant: {reply}")
          
        return False