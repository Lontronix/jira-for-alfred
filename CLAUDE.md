You are helping me update an already existing alfred workflow for viewing Jira tickets in a way that works for me.

I expect you to refer to these links when I ask you to make changes that impact the interaction between the included python scripts and alfred.

## Alfred Workflow Documentation

- Getting Started - https://www.alfredapp.com/help/workflows/getting-started/
- Workflow Editor and Palette - https://www.alfredapp.com/help/workflows/getting-started/editor-and-palette/
- Script Filter JSON Format - https://www.alfredapp.com/help/workflows/inputs/script-filter/json/
- Script Filter Input - https://www.alfredapp.com/help/workflows/inputs/script-filter/
- Run Script Action - https://www.alfredapp.com/help/workflows/actions/run-script/
- Advanced Workflow Topics - https://www.alfredapp.com/help/workflows/advanced/
- Variables in Workflows - https://www.alfredapp.com/help/workflows/advanced/variables/
- Arg and Vars Utility - https://www.alfredapp.com/help/workflows/utilities/argument/
- Show Alfred Utility - https://www.alfredapp.com/help/workflows/utilities/show-alfred/
- Workflow Outputs - https://www.alfredapp.com/help/workflows/outputs/
- Exporting and Sharing Workflows - https://www.alfredapp.com/help/workflows/advanced/sharing-workflows/
- Understanding Scripting Environment - https://www.alfredapp.com/help/workflows/advanced/understanding-scripting-environment/

## Updating Alfred Workflow Bundle

The workflow bundle file is `Jira (Lonnie).alfredworkflow` in the repository root. This is a zip archive containing:
- `info.plist` - Workflow configuration (connections, objects, keybindings)
- `jfa/` - Python source code directory
- `icon.png` - Workflow icon

### Process for Making Changes

**IMPORTANT: Always update the repository workflow bundle, not just temp copies!**

1. **Extract the workflow to a temp directory:**
   ```bash
   mkdir -p /tmp/workflow-edit
   unzip -q "Jira (Lonnie).alfredworkflow" -d /tmp/workflow-edit
   ```

2. **Make changes:**
   - **Python code changes:** Edit files in `jfa/` directory in the repository, then copy to temp:
     ```bash
     cp jfa/*.py /tmp/workflow-edit/jfa/
     ```
   - **Workflow structure changes:** Edit `/tmp/workflow-edit/info.plist` using Read/Edit tools

3. **Repackage the workflow back to the repository:**
   ```bash
   cd /tmp/workflow-edit
   zip -qr "/Users/l.gerol/Developer/Source.dev/jira-for-alfred/Jira (Lonnie).alfredworkflow" .
   cd -
   ```

4. **Clean up temp directory:**
   ```bash
   rm -rf /tmp/workflow-edit
   ```

5. **Verify the update:**
   ```bash
   ls -lh "Jira (Lonnie).alfredworkflow"
   ```

### Common Pitfalls to Avoid

- ❌ DON'T just edit files in `/tmp` and forget to repackage to the repository
- ❌ DON'T leave temp directories around - clean them up
- ✅ DO always update the repository's `Jira (Lonnie).alfredworkflow` file
- ✅ DO update Python source files in `jfa/` first, then copy them during packaging
- ✅ DO verify the final .alfredworkflow file is in the repository root
