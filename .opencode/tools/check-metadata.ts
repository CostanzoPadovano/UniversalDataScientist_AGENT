import { tool } from "@opencode-ai/plugin"
import path from "path"

export default tool({
  description: "Check metadata table columns, missing values, duplicate IDs, and sample counts",
  args: {
    input: tool.schema.string().describe("Path to CSV or TSV metadata file")
  },
  async execute(args, context) {
    const script = path.join(context.worktree, "scripts", "check_metadata.py")
    const result = await Bun.$`python3 ${script} ${args.input}`.text()
    return result.trim()
  }
})
