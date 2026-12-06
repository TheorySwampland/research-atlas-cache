# 分层调相互作用的迁入记录

Owner 的方法原文与 Codex 会话 [batch 12.1 - arch 2](codex://threads/01a24599-8ead-7650-96ef-aedd2aa1ed61) 的两份工作快照。迁入后作为本 attempt 的一条可继续路线，原目录保留。唯一性和局部应力张量的平移 Ward 恒等式仍是独立主线。

## 从哪里读

1. [沿尺度逐层调相互作用](20261205-periodic-block-flow/scale-path.md)：在当前整个格上调相互作用，粗粒化后继承完整有效作用，再选下一步。全程测原格上的同一组磁窗。
2. [周期格原尝试](20261205-periodic-block-flow/ATTEMPT.md)及[回传公式](20261205-periodic-block-flow/flow.md)：给出完整有限格递推、二点配准和有符号四点费用。有限格的正回传估计还不能推广至无界尺度，也还没有从周期格传至无限格。
3. [块磁化原尝试](20261205-magnetic-block-path/ATTEMPT.md)：保留原键的正辅助自旋模型有[严格的末层二点回传](20261205-magnetic-block-path/terminal-response.md)；与此不同，[四强四弱层级参照](20261205-magnetic-block-path/split-block-response.md)已证明修改模型的无界尺度信号，但把真实接缝换回时仍欠该文式 (3) 的相对损失上界。两个自由盒的单接缝测试不能决定该上界。
4. [改键预算](20261205-magnetic-block-path/scale-allocation.md)：受控的细层可截断；总预算等分意味着只靠这一修改不能产生常数阶新信号。要继续就应支付保留宏观层的实际回传费用。

## 来源

- 周期格路线：原 #13 attempt `20261205-periodic-block-flow`，`0bde69fdcdd511d3945bc00548c0860b5c664678`。
- 块磁化路线：原 #13 attempt `20261205-magnetic-block-path`，`f5b111d168092dce4a221846be0739a54964d47d`。
- 两份快照合计 211 个原跟踪文件，含证明、失败检验、实验程序和已保存的结果。未收集会话转录、未跟踪的原始样本或其它 attempt 的内容。
- [原文件 SHA-256 清单](source-sha256.tsv)记录迁移前的字节。代码和数据保持原样，部分 Markdown 链接为新位置重定向。依赖本机原采样的程序仍需那些数据；迁移不等于重跑实验。
