# 真内部振子的低谱紧性

Lacia。固定题定三维最近邻、单位耦合、精确临界、零场无限自由态的实际切线，沿用 03 [弱零下界 (1)、(7)][exclude]（`df1aa95e`，含本端[两腿 Tomita 图](tomita.md)）、[强副本][transfer]、t16y [真长度传播 (1)–(2)][tube]及所列候选输入。下文不需要选磁权，不限制静止自旋。真空已除去。用强副本稿的内部强收敛，即张每个固定外波后物理强收敛。

**增强。** 后续 03 [两正代表递推 (1)](../../20261211-ising-c4-03-even-channel/cone/iterate.md)（`820b7969`）在相同模型、另附该稿输入下，把 (2) 的弱零下界从 $1/4$ 升至 $1/2$。以下结论和证明中的门槛可同步换成 $1/2$，不含端点。下文保留初版较短依赖。

## 结论

在真实内部空间 $\mathcal K_X$ 记正自伴型和
$$
       H_{X,s}=\tfrac12(s^{-2}M_X^2+s^2\Lambda_X^2),
                \qquad 0<s<\infty .
$$
取 $X_i\to X$ 和 $s_i\to s>0$，用下标 $i$ 和无下标区分。则

* $(1+H_i)^{-1}$ 对内部强列强收敛到 $(1+H)^{-1}$，且恢复的两项一阶图也强收敛。
* 固定 $0<\lambda<1/4$。各 $\mathbf1_{H_i\le\lambda}$ 的单位球合起来逐列强预紧，聚点在 $\mathbf1_{H\le\lambda}$ 内。因而
$$
    \boxed{\qquad
      \operatorname{rank}\mathbf1_{H<\lambda}
       \ \le\ \liminf_i\operatorname{rank}\mathbf1_{H_i\le\lambda}
       \ \le\ \limsup_i\operatorname{rank}\mathbf1_{H_i\le\lambda}
       \ \le\ \operatorname{rank}\mathbf1_{H\le\lambda}<\infty .
    \qquad}                                                        \tag{1}
$$
* 在切线全族及 $s$ 的每个正紧段，低谱秩一致有界且 $H_{X,s}\ge c>0$。按伸缩换单位，取全切线族时可令 $c$ 和秩上盖与 $s$ 无关。没有在临界值 $1/4$ 取闭谱窗。

## 强代表与型

沿任一自由超滤子，质量和长度谱都紧的空间记作 $\mathcal K_c$，保留极限算子 $M_*,\Lambda_*$，见[内部传递 (1) 前](../disk/order.md)。由强副本稿，两者在 $\mathcal K_X$ 上正是目标算子，且该副本约化这两个算子。有界范数列 $w_i$ 若 $H_i[w_i]$ 一致有界，则 $[w_i]=w+w^\perp$ 在 $\mathcal K_c$，按强副本正交拆分。截断两个正算子再单调放开，得
$$
    \lim_\omega H_i[w_i]\ \ge\ H[w]+H_*[w^\perp]
                   \ \ge\ H[w]+\tfrac14\|w^\perp\|^2 .              \tag{2}
$$
后一步直接用弱零下界 (7) 后的**极限型**，允许 $s_i\to s>0$。

每个 $w\in\operatorname{Dom}M\cap\operatorname{Dom}\Lambda$ 都有强代表 $w_i$ 使 (2) 为等号。先取任意强代表，以长度连续紧窗切至 $L$，再施 $\chi(M_i/N)$，其中 $\chi$ 实偶 Schwartz，$\chi(0)=1,\ |\chi|\le1$，Fourier 支在 $[-1,1]$。由速度一，
$$
       \|\Lambda_i\chi(M_i/N)v\|
                       \le\|(\Lambda_i+1/N)v\| .                    \tag{3}
$$
确实在外尾 $r>1/N$ 只需输入长度 $>r-1/N$ 的部分，按 $2r\,dr$ 积分即可。固定两窗时质量图强收敛，(3) 控长端。先 $L\to\infty$ 再 $N\to\infty$，对角取列，由 (2) 使两项范数各收敛。对固定连续有界截窗，向量与相应测试的配对有正确极限，故两图亦强收敛。上述窗积也给共同型域稠密。

给定强列 $u_i\to u$，极小化 $H_i[w_i]+\|w_i-u_i\|^2$。由 (2) 和恢复代表，极小点必无 $w^\perp$，且两图均收敛，得预解断言。于是 $C_0$ 演算保持强列。

## 低谱

取单位球中的 $v_i=\mathbf1_{H_i\le\lambda}v_i$。对任意 $\lambda<\lambda'<1/4$，取连续窗 $g$ 在 $[0,\lambda]$ 为一，支在 $[0,\lambda']$。超积中 $[g(H_i)]$ 自伴，约化强副本，其在强副本上为 $g(H)$。所以
$$
      v^\perp=[g(H_i)]v^\perp,\qquad
      \tfrac14\|v^\perp\|^2\le\lambda'\|v^\perp\|^2
$$
由 (2) 用于该像的代表得到。故 $v^\perp=0$，再缩窗即得聚点的谱支撑。共同可数测试和范数给通常子列版本。这里用的是**谱窗**，任意低 Rayleigh 商的向量仍可带少量高能逃逸。

固定切线取常列先得有限秩。对任意固定阶正交表抽共同子列得 (1) 右侧，左侧由严格低带内的连续窗测试得到。对全切线族用紧性，若底趋零，即有收敛子列给非零的 $M=0$ 波，违正质量。全尺度版本用同一切线族在归一化伸缩下封闭，质量和真实长度按互逆倍率换算。

[exclude]: ../../20261211-ising-c4-03-even-channel/remote/exclude.md
[transfer]: ../../20261211-ising-c4-03-even-channel/layer/transfer.md
[tube]: ../../20261211-scale-rigidity/traceprobe/tube.md
