# 磁系数全一时位移差的稀疏小值

Lacia，t16v。采用[位移差端点 (1)–(3)](endpoint.md)、07 [全部正虚度比 (1)–(2)][sector]、t16x [任意试腿 (1)–(2)][central]、t16y [调和初值的截断 (1)–(4)][ims]及各自所列候选输入。下面的过去幂界还用位置零点无原子及固定窗的弱连续性。按 t16x [变比稿 (4)][dual] 可直接用磁预解波的质心窄窗上盖。目标是把关于单枚调和分布的限制转成真实磁源在一整段检测参数上的限制。

## 假设与结论

固定非空紧双向伸缩不变集 $\mathcal K$，由题定实际切线组成。在 $\mathcal K$ 上假设[质心检验][test]的条件
$$
                      c_j(X)=1\qquad(j=1,2,\ldots).                \tag{H}
$$
令 $\mathcal N_Y(R),D_Y(p),J_Y(p)$ 如[端点稿](endpoint.md)，写
$$
     X_{Y,R}=Y_{[1/\sqrt R]},\qquad
     h_X(t)=\sqrt{K_X(1/t)/t}.
$$
取 $0<\eta<\eta_*$，其中 $\eta_*$ 为 07 [全正虚度稿][sector] 在正实轴上的共同余幂。固定 $B<\infty$。以 $\mathcal A_B$ 表 $R\ge3$、$X_{Y,R}\in\mathcal K$ 且 $\mathcal N_Y(R)\le B$ 的所有 $(Y,R)$。则存在 $c_{B,\eta}>0$、$S_0>1$ 使
$$
 \boxed{\begin{aligned}
     \liminf_{\substack{R\to\infty\\ (Y,R)\in\mathcal A_B}}
                           D_Y(R/S)&\ge c_{B,\eta} S^\eta
                                               &&(S\ge S_0),\\
     \lim_{S\to\infty}
        \liminf_{\substack{R\to\infty\\ (Y,R)\in\mathcal A_B}}
                           D_Y(RS)&=+\infty .
 \end{aligned}}                                                     \tag{1}
$$
两处均先固定 $S$。首行排除了位移差有界且过去任一较小幂加权后有界的序列。第二行还使以后任意足够远的固定倍率不能维持有界。若 $\mathcal A_B$ 上 $R$ 有上界，下极限按正无穷取。

特别地，
$$
 \boxed{\quad
  \lim_{L\to\infty}
    \sup_{Y\in\mathcal K,\ b\ge\log 3}\frac1L
      \left|\{t\in[b,b+L]:\mathcal N_Y(e^t)\le B\}\right|=0 .
       \quad}                                                       \tag{2}
$$
此处为 Lebesgue 长度，即上 Banach 密度为零。允许 $Y$ 随窗口改变。故若这份上密度对某个门槛为正，或在一列任意长的对数段上有共同的一次平均上盖，都能排除 (H)。

## 过去的严格正幂

取 $\mathcal A_B$ 中 $R_j\to\infty$，令 $X_j=X_{Y_j,R_j}\to X$ 并抽到[端点稿 (2)](endpoint.md)的初值 $C$。由 (H)，$X\in\mathcal K$ 可以使用 07 的全一主项。记
$$
   C_L=\mathbf1_{\Lambda\le L}C,\quad
   \kappa_0=\frac1{2\sqrt{2\pi}},\quad
   V=I[(1+m^2)^{-1}],\quad \Phi=I1,\quad
   A_q=\mu(\cos(qx)).
$$
由端点结论，$\|C_L\|\le C_B(1+L)^{1/2}$。以下证明
$$
 \boxed{\qquad
         h_X(1/L)\|C_{3L}\|\ge c_{B,\eta} L^\eta
                                                \qquad(L\ge L_0).
        \qquad}                                                     \tag{3}
$$
这里的常数对该类初值一致。

取实偶 Schwartz 函数 $\phi$，$\phi(0)=1$，Fourier 支在 $[-1,1]$，令 $v_L=\phi(LM)C_{3L}$。由 [t16y 余弦波传播][ims] 及 $\cos(tM) C=C$，
$$
      \mathbf1_{\Lambda\le L}v_L=C_L,\qquad
      \|v_L\|\le C\|C_{3L}\|,\qquad
                        \langle v_L,\Phi\rangle=\kappa_0 .          \tag{4}
$$
末式可用 $\Phi$ 的光滑短余弦窗逼近，逼近波的长度小于 $L$ 时配对已为常数。特别这里用的是调和初值在**全部内部重数**上的性质。

固定非负光滑概率窗 $\psi$ 支在 $(1,2)$，记 $A[Q]=\int\psi(v)A_{Qv}dv$。对任意固定 $Q\ge2$，有
$$
    \|\phi(LM)(A[Q] V-\Phi)\|
                          \le C_{Q,\eta} h_X(1/L)L^{-\eta}.         \tag{5}
$$
确实在 $q=Qv$ 用 [07 正实轴][sector]，取 $d=q^{-2}$ 并把分母规范还原，得 $M\le u\le1$ 上的范数上盖 $C_{Q,\eta}h_X(u)u^\eta$。在 $1/L$ 以上的二幂带乘 $\sup|\phi(LM)|$，由滑动上幂和快降可和。$M>1$ 的部分对 $A[Q]V$ 用普通范数，对 $\Phi$ 用磁质量累计多项式上盖。全程只把 $Q$ 看作一枚固定大数，未向虚度比趋零的边界要统一代价。

另一方面可先选 $Q$ 充分大，再使 $L$ 足够大，令
$$
                     |\langle v_L,A[Q]V\rangle|\le\kappa_0/2 .      \tag{6}
$$
为核对一致性，$V$ 由 [t16w 单磁余弦支撑][scalar] 有共同指数长度尾，也可取 [t16x 磁窗 (6)][central] 的 $n=1$。因 $A[Q]$ 与长度对易且范数至多一，$v_L$ 在 $\Lambda>L$ 上的贡献至多 $C_B\sqrt{1+L}\,e^{-cL}$。在 $\Lambda\le L$ 上以 $C_L$ 代替，先按长度二幂段求和，仅保留某个固定大 $L_1$ 以内，余项任意小。内段用 $C_B\sqrt{1+L_1}\|A[Q]V\|$ 上盖。此范数随 $Q\to\infty$ 一致趋零，由 [t16x 质心窄窗 (4)][dual] 及余弦窗快降分片即得。这里只需定性小量，亦可用 $\mu(\{0\})=0$ 和固定光滑窗的连续性，在紧集上按单调近似得到。于是 (6) 成立。将 (5) 与 $C_{3L}$ 配对，用 (4)、(6)，得到 (3)。

## 将初值两端换回水平动量

由 [端点稿 (2)](endpoint.md) 及定标
$J_Y(Rq)=J_Y(R)\,h_{X_{Y,R}}(\sqrt q)^2$，对每个固定 $q>0$ 有
$$
   \liminf_j D_{Y_j}(R_j q)\ge
    2\pi\,h_X(\sqrt q)^2\|e^{-q\Lambda^2/2}C\|^2
           \ge(2\pi/e)\, h_X(\sqrt q)^2\|C_{1/\sqrt q}\|^2.         \tag{7}
$$
取 $q=1/(3L)^2$，用 (3) 和固定三倍的滑动界得到 (1) 首行。给定 $S$ 后可一开始就在原下极限上选子列，常数独立于 $S$。

对小长度用 $v_1=\phi(M)C_3$。它有任意固定阶的一致质量图上盖，且接触固定为 $\kappa_0$。由 [t16x 任意试腿 (1)][central] 取该稿 $p=0$，有
$$
                     h_X(T)\|C_{1/T}\|\longrightarrow\infty
                                      \qquad(T\to\infty)
$$
一致于上述初值。代入 (7) 取 $q=T^2$，得 (1) 次行。若只需排除较小幂的过去上盖，可以不使用这份任意试腿结论。

## 位移差的小值

由 [10 位移差 (4)][inc] 将积分限在 $[1/2,1]$，利用 $m_Y$ 非增，得到
$$
             D_Y(R)\le C \mathcal N_Y(R)+o(1)
                                                 \qquad(R\to\infty)
$$
一致于 $Y$。故由 (1) 首行，取足够大的 $T>0$，对任意固定 $H>T$，当 $R$ 充分大、$(Y,R)\in\mathcal A_B$ 时，在 $S\in[e^T,e^H]$ 上均有 $\mathcal N_Y(R/S)>B$。将逐个固定 $S$ 的结论改为整段时，只须先在间距不超过 $\log 2$ 的有限个对数网格点应用 (1)，再用非增性和固定两倍滑动下盖。因而上述阈值可以依赖 $H$。

在每段长度 $H$ 的对数区间内，只要它的起点够大，满足 $\mathcal N_Y(e^t)\le B$ 的所有点的直径至多 $T$。否则在较后的点用上一段即矛盾。前面的有界初段长度除以总长趋零。先将总长送至无穷，再让 $H$ 任意大，得到 (2)。

最后，若 (H) 成立，则每个 $0\le\kappa<\min(1/4,\eta_*)$ 都满足
$$
 \boxed{\quad
        \inf_{Y\in\mathcal K}
               \sup_{3\le p\le R}(p/R)^\kappa D_Y(p)
                            \longrightarrow+\infty .
       \quad}                                                       \tag{8}
$$
若失败，(3) 的初值也能直接由 [t16y 变化起点 (1)–(2)][history] 在 $N_j=1$ 的历史下得到，且该稿 (2) 给 $h_X(1/L)\|C_L\|\le C L^\kappa$，与取 $\eta>\kappa$ 的 (3) 矛盾。也可由 [10 位移式 (4)][inc] 及滑动幂先验证 (1) 所需的位移差上盖，再用 (1) 首行。这里没有对可能的无界序列采用保持磁标定的重归一化。

**界限。** 上述条件后果没有从 (H) 单独推出矛盾。尚不知真实磁源的归一密度在较小幂权下有一列有界历史，也没有排除低于任意固定门槛的时刻确实稀疏。已核对换元、固定横频与大长度的取限顺序及有限网格上的密度论证。未独立审定 07 的全部虚度比和 t16x 的任意试腿证明。

[inc]: ../../../20261211-ising-c4-10-replica-coupling/orbit/increment.md
[sector]: ../../../20261211-ising-c4-07-radial-comparison/pole/sector.md
[history]: ../../../20261211-scale-rigidity/sphere/history.md
[central]: ../../../20261211-ising-kac-fold/generator/central.md
[dual]: ../../../20261211-ising-kac-fold/generator/dual.md
[ims]: ../../../20261211-scale-rigidity/lacunary/ims.md
[scalar]: ../../../20261211-conformal-locality/light/scalar.md
[test]: ../../shell/ground/centroid.md
