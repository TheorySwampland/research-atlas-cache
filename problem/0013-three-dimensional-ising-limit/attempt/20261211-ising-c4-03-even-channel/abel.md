# 红外测试同时决定一段增长阶数的极点系数

ising-03，Lacia。2026-12-12 UTC。取三维临界最近邻实际切线的增广网。使用 t16w [红外磁测试 (1)–(4)](../20261211-conformal-locality/light/residue.md)、[磁谱与支撑 (1)–(2)](../20261211-conformal-locality/light/scalar.md)，02 [全尺度系数 (1)–(3)](../20261211-ising-c4-02-entropy/front/coefficient.md)、[中心 (1)](../20261211-ising-c4-02-entropy/front/boundary.md)、[轮廓稿 (3)–(7)](../20261211-ising-c4-02-entropy/front/contour.md)和各自的候选上游。轮廓稿取 Git blob 前缀 b4cdfdbcb。固定阶纪录用 07 的结果，按 02 的编号，$j$ 从一开始。单切线部分不要求磁权。

## 一条实际切线

写 $X^{[q]}=\sigma_{-\log q}X,\ A_q=\mu(\cos(qx)),\ V_{q,j}=J[(1+m^2/q^2)^{-j}]$，$\Lambda$ 为真实长度。$c_j$ 为磁首项，$h_j=1-c_j$。选定 $k\ge1$，令 $L_t(X)=\int(1+m^2/t^2)^{-k}d\rho_X(m)$，$L_t\asymp n_X(t)=K_X(1/t)/t$。若一枚 $X$ 满足
$$
       \liminf_{t\downarrow0}
          \frac{\|e^{-b\Lambda}V_{t,k}\|}{L_t(X)}<\infty
                     \qquad\text{对某个 }b>0 ,
                                                                  \tag{1}
$$
则对任意 $0<l<L<\infty$，
$$
 \boxed{\qquad
    \lim_{q\to\infty}\,
       \sup_{\substack{j\in\mathbb N\\l q^2\le j\le L q^2}}
                     |c_j(X^{[q]})|=0 .
       \qquad}                                                     \tag{2}
$$
即同一条轨道上整个区间的 $h_j$ 均趋一。$k=1$ 时 (1) 就是 t16w 的红外稿 (2)，该稿所得的是每个充分大 $q$ 至少有一个阶数。软输入也可把 $V_{t,k}$ 换成 $J[e^{-m^2/t^2}]$，分母随之换成同一函数的磁质量积分。

证明。取 $t_i\downarrow0$ 使 (1) 的向量比弱趋 $g$。固定任意 $j,q$，只要 $q>b$，由全尺度系数稿的固定阶误差与 $A_q$ 对 $\Lambda$ 的强交换，
$$
      c_j(X^{[q]})=\langle g,A_q e^{b\Lambda} V_{q,j}\rangle .        \tag{3}
$$
同一个弱极限可用于每一组参数。先固定参数送 $i\to\infty$，没把任意阶数的误差上盖当成一致的。对 Gaussian 输入用所引红外稿同一分带。

令 $G_s=J[e^{-s m^2}]$。在 (2) 的参数范围内，
$$
    \|e^{b\Lambda}(V_{q,j}-G_{j/q^2})\|\longrightarrow0
                     \quad\text{一致}.                             \tag{4}
$$
事实上 $V_{q,j}=\mathbb E G_T$，其中 $T$ 为形状 $j$、率 $q^2$ 的 Gamma 变量。$G_s$ 在正紧段按该指数图连续，且有某个有限的 $N,C_b$ 使
$$
       \|e^{b\Lambda}G_s\|
              \le C_b (1+s^{-N})e^{C_b s}\qquad(s>0).
$$
核验时把 Fourier 长度的 Gaussian $(4\pi s)^{-1/2}e^{-r^2/(4s)}$ 乘偶的单位长度分割。支在 $n-1\le |r|\le n+2$ 的片（首片容纳零）在 Fourier 逆变换后由前两阶导数的一次范数给出 $(1+m^2)^{-1}$ 上盖，系数至多 $C(1+s^{-N})(1+n)^N e^{-(n-1)_+^2/(4s)}$。余弦支撑使真长度代价至多 $e^{b(n+2)}$。合并求和并放大 $C_b,N$ 即可。Gamma 负整数矩与指数矩在 $j/q^2\in[l,L]$、充分大 $q$ 上有共同上盖，任一固定倍的费用都可承担。$T$ 的方差至多 $L/q^2$，故由紧段一致连续性和一致平方可积性得 (4)。

由 06 [位置零集 (2)](../20261211-c4-06-exterior-response/scalar/atom.md)及 t16w [零长度排除 (1)](../20261211-conformal-locality/midpoint/exclude.md)，$A_q$ 弱趋零。具体对每个固定向量，标量位置测度绝对连续，故其余弦变换趋零，再用极化。收缩上盖使此结论在第二槽的紧集 $\{e^{b\Lambda}G_s:l\le s\le L\}$ 上一致。代回 (3) 得 (2)。

## 一列磁权平均足够

现在用 02 [磁权概率 (1)–(2)](../20261211-ising-c4-02-entropy/weight.md) $\pi$，权维数 $1/2+\delta$，$\delta\in(0,1/4)$。以下直积分范数按 $\pi$ 取。只需有某个 $b>0$ 及 $k$ 使
$$
      \liminf_{t\downarrow0}
             t^{-4\delta}\|e^{-b\Lambda}V_{t,k}\|^2<\infty ,
                                                                  \tag{5}
$$
就有一份 $\pi$ 正测度集合的 $X$ 逐个满足 (1)。特别每个充分大的 $j$ 都有 $h_j$ 在 $\operatorname{supp}\pi$ 不恒为零，甚至可沿一条指定源轨道取 $q=\sqrt j$ 使 $h_j(X^{[q]})\to1$。

取满足 (5) 的子列。按共同磁质量律 $c_\delta m^{2\delta-1}dm$，$c_\delta=1/(2\pi\Gamma(2\delta))$，
$$
        \int t^{-2\delta} L_t\,d\pi
           = c_\delta\int_0^\infty (1+r^2)^{-k} r^{2\delta-1}dr>0.
$$
而 $t^{-2\delta}L_t$ 在该列的二次范数有界。确实各切线有
$$
     L_t(X)\le C \langle V_{t,k},G_1\rangle
            \le C \|e^{-b\Lambda}V_{t,k}\|_X
                         \|e^{b\Lambda}G_1\|_X
                      \qquad(t\text{ 充分小}),
$$
第一步因为归一质量权在 $m\le1$ 的比例一致趋一，尾至多 $C t^{2k}/n_X(t)$，第二个向量有上述一致上盖。因而可取共同的 $c,p>0$ 使每个所选 $t$ 都有 $\pi(t^{-2\delta}L_t>c)>2p$。由 (5) 可再要求 $t^{-2\delta}\|e^{-b\Lambda}V_{t,k}\|_X\le C$，仍剩至少 $p$。取事件的上极限即得断言。没有把磁权概率当作不变概率。

## 内侧 Abel 值

另给一个与 (5) 分开的条件。设真实长度 Mellin 乘子 $\mathfrak m$ 从上半面全纯延至 $\Im z>-\delta$，且在某列 $\epsilon_i\downarrow0$ 上
$$
             \sup_i\|\mathfrak m(-i\delta+i\epsilon_i)\|<\infty .
$$
这时用 02 中心稿的概率 $\omega$ 定义
$$
      b_j(\epsilon)=\epsilon\int_{-\infty}^0 e^{\epsilon u}
                                  \int h_j(\sigma_u Y)d\omega(Y)\,du .
$$
则
$$
 \boxed{\qquad
           \lim_{j\to\infty}\limsup_{i\to\infty}
                             |b_j(\epsilon_i)-1|=0 .
        \qquad}                                                    \tag{6}
$$
这里只取指定列，未声称每个固定 $j$ 的 Abel 平均存在。若 $\mathfrak m(-i\delta+i\epsilon)$ 在全 $\epsilon\downarrow0$ 弱收敛，才从下面推导得到全参数极限。

确实 $\mathfrak m^\sharp(z)=\mathfrak m(\bar z)^*$，则 $\mathfrak m^\sharp(z)\mathfrak m(z)=1$ 在 $|\Im z|<\delta$ 成立，由无零长度和等距给实轴恒等式，再作全纯延拓。用轮廓稿 $C_j,D_j,U_\infty,a_\delta$ 的记号。按其 (4)、(6)，$z_i=i\delta-i\epsilon_i$ 时
$$
   a_\delta b_j(\epsilon_i)=
           j^{(\delta+iz_i)/2}\mathfrak m^\sharp(z_i)
                 \widehat C_j(z_i)+o_j(1).
$$
固定 $j$ 时额外因子趋一。上式按 $i\to\infty$ 取上极限，轮廓稿 (7) 对第二槽在 $i\delta$ 邻域的范数误差随 $j\to\infty$ 一致趋零。第一槽仅用所列共同界。故乘积可换为 $U_\infty(z_i)$，后者趋 $a_\delta>0$，证明 (6)。

这些条件没有给出相反方向的动力学估计。特别 (2) 不要求 $j$ 固定，不能直接用成 06 固定阶检测的无误差版本。
