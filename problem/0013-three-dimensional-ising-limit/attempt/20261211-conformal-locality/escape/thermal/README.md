# 热振幅也能检验边际方向

* **范围**　只给定一条有尺度律的实际切线 $Q$。$\Delta$ 是其磁维数，$\lambda$ 是热首能量，$\varepsilon$ 为热单位态。$M$ 为翻号偶标量能量三空间。$X$ 是任意实际切线，$b(t)$ 为[单点停留稿](../../choice/beta/residence.md)的双窗及固定盒报告距离。
* **状态**　数学候选推导，所引上游未独立全文复核。统一振幅上盖和低能谱条件尚未证明，C 仍开放。
* **结论**　记 $k_Q(v)=\langle O_\varepsilon(\infty)O_v(e_1)O_\varepsilon(0)\rangle_Q$。长停留段的热双臂对数减去参考幂后，其一次项为 $4\pi$ 乘 $k_Q$ 沿实际轨道的求和。这个方向与两磁系数 $c_Q$ 可以不同。

## 证明入口

取 $L=4$，$t_j=t+jL$，$r_j=e^{t_j}$。假设 $[t,t+nL]$ 向两端各延长 $20\delta^{-1/8}$ 后都有 $b\le\delta$。以 $z(t)\in M$ 表[固定有限组磁读数](../bootstrap.md)的坐标，$p_X(r,R)$ 为内外标准正磁窗平方的协方差，各按所在长度取磁单位，近径允许改为一。则
$$
      \log p_X(r_0,r_n)+\lambda nL
           =4\pi L\sum_{j=0}^{n-1} k_Q(z(t_j))+O(1)+n\,o(\delta).   \tag{1}
$$
对数上的 $O(1)$ 在整段只计一次。$p_X$ 与相应原格逼近下的两臂 $P$ 有共同正上下比较，比较常数不依赖半径比。

* [高精度报告 (1)](response.md)在固定少数壳上允许报告精度随 $\delta$ 以小负幂提高。使用本端一次 Taylor 的单格相对误差及虚拟分数，保留每个壳的磁单位修正。
* [端点比较 (1)–(4)](contact.md)以 $Q$ 的热态定义固定报告测试，按 t13s [闭环带](../../../20261211-tangent-uniqueness/shell/plateau/split.md)的方法，比较间隔两步与三步的两端协方差。有限部分的接触校正由伸缩精确抵消。只在 $Q$ 内使用球面传递。
* [长段乘积 (1)–(6)](iteration.md)由热秩一行列式及正窗比较保证每个小分母有相对屏蔽误差。转到共同空间后，归一预测误差与右端近似特征方程误差相乘，故每步的历史依赖只花 $O(\delta^{9/5})$。

## 选择推论

令 $p,B,\nu$ 如[振幅稿](../amplitude.md)，其中 $B$ 指该稿的一步齐次向量场。可任取一个实线性子空间 $W\subset\mathbb R^2$。设有 $C,\eta>0$，使任一实际切线 $X$ 在任意 $[s,t]$ 满足 $\sup_{s\le u\le t} b(u)\le\eta$ 时，对每个单位向量 $(\alpha,\beta)\in W$ 有
$$
   |\alpha\log\rho_s(t-s)
           +\beta(\log p_X(e^s,e^t)+\lambda(t-s))|\le C.            \tag{2}
$$
置 $K_W=\bigcap_{(\alpha,\beta)\in W}\ker(\alpha c_Q+\beta k_Q)$。若
$$
       \dim{\bf1}_{(0,3)}(D)\mathcal H_c=1,\qquad
       y\in K_W,\ \ B(y)=u y,\ \ u\ge0
                              \quad\Longrightarrow\quad y=0,       \tag{3}
$$
则有 Comparator C。特别可只假设热振幅有界。若两者都受控，在 $\dim M=2$ 且 $c_Q,k_Q$ 线性无关时，三点型 $C_Q$ 和四点型 $D_Q$ 都可以恒零。

证明沿[振幅稿](../amplitude.md)。在 (1) 的左端加磁振幅时，按[一次 Taylor](../../choice/drift/affine/taylor.md)及[任意固定倍率换元 (2)](../../choice/drift/affine/virtual.md)，$\log\rho_t(nL)=4\pi L\sum_{j<n}c_Q(z(t_j))+O(n\delta^2)$。因 (2)，$\sum_{j<n}(\alpha c_Q+\beta k_Q)(z(t_j))$ 至多为 $O(1)+n\,o(\delta)$。在完整解的反证中，任一固定时间段上 $n=O(\delta^{1-p})$，乘 $\delta^{p-2}$ 后误差趋零。步长 $L$ 可以不同于停留稿的 $\ell=\log2$，因为任意固定有界时间平移使 $z$ 仅差 $O(\delta^2)$，由一次展开和同一倍率换元，重取双窗单位消去纯增益项。故这也是同一完整解的 Riemann 和，仍迫使常值解在 $K_W$，(3) 排除非零常值解。

反向首项聚点 $y$ 在每个固定比的 $T$ 区间都满足 $T^\nu z(-T)=y+o(1)$，见[振幅稿反向首项](../amplitude.md)。取 $[T_i,e^A T_i]$，$A>0$ 固定，$\delta=C_0 T_i^{-\nu}$。由轮廓幂上盖可留出所需的两端余量。此段主项为 $4\pi(\alpha c_Q+\beta k_Q)(y)$ 乘 $\int_{T_i}^{e^A T_i}s^{-\nu}ds$，误差 $O(1)+o_A(T_i^{1-\nu})$。$O(1)$ 与 $A$ 无关。若 $\nu<1$，固定 $A$ 即迫使系数为零；若 $\nu=1$，先送 $i\to\infty$ 再送 $A\to\infty$ 也得零。于是 $y\in K_W$，由 (3) 及[快速反向排除](../transport.md)完成选择。
