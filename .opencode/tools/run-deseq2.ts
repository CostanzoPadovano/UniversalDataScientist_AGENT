import { tool } from "@opencode-ai/plugin"
import path from "path"

export default tool({
  description: "Run a DESeq2 differential expression analysis from counts and metadata",
  args: {
    counts: tool.schema.string().describe("Path to counts TSV or CSV"),
    metadata: tool.schema.string().describe("Path to metadata TSV or CSV"),
    design: tool.schema.string().describe("Design formula, for example ~ batch + condition"),
    contrast: tool.schema.string().describe("Contrast as factor,test,reference"),
    outdir: tool.schema.string().describe("Output directory")
  },
  async execute(args, context) {
    const script = path.join(context.worktree, "scripts", "run_deseq2.R")
    const result =
      await Bun.$`Rscript ${script} ${args.counts} ${args.metadata} ${args.design} ${args.contrast} ${args.outdir}`.text()
    return result.trim()
  }
})
