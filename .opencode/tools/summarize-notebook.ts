import { tool } from "@opencode-ai/plugin"
import path from "path"

export default tool({
  description: "Summarize imports, file reads, saved outputs, and plotting calls from a Jupyter notebook",
  args: {
    input: tool.schema.string().describe("Path to a .ipynb notebook")
  },
  async execute(args, context) {
    const script = path.join(context.worktree, "scripts", "summarize_notebook.py")
    const result = await Bun.$`python3 ${script} ${args.input}`.text()
    return result.trim()
  }
})
