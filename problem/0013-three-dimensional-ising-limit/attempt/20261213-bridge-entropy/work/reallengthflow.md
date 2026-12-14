# 真长度单矩沿实际伸缩的单向控制

## 1　同一条伸缩轨道上的不等式

用[单轨谱稿](reallength.md)的记号与候选前提，另用[实热稿第 2 节](coneflow.md)的统一磁滑动指数 $0<\delta_+<1/4$。这里**不取磁平均**。记
$$
          B_n(Y)=2n b_n(Y),\qquad q_a(Y)=a K_Y(a).
$$
$n$ 为正整数。以下是纸面候选。

**定理。** 任意固定 $0<\gamma<1/3-\delta_+$，存在常数 $C_\gamma$，使任一实际归一切线 $Y$、全部充分大整数 $k\ge n$ 都有
$$
   \boxed{\quad
    q_{\sqrt{k/n}}(Y)\,
       B_k(\sigma_{\frac12\log(k/n)}Y)
                    \le B_n(Y)+C_\gamma n^{-\gamma} .
      \quad}                                                        \tag{1}
$$
常数及 $n$ 门槛均不依赖 $Y,k$。例如 $k=2n$ 时，在提高阶数与距离单位相配的轨道上有可和的单侧误差。这条方向与[磁权下的逐阶控制](coneflowmoment.md)使用不同的量词。

另一种表述保留临界谱的端点。记 $x$ 在任一固定正紧段 $J$ 上，
$$
 D_X(t,x)=2tx\,P_t(k_{tx^2}(tm^2)),\qquad
             k_z(y)=e^{-y}y^z/\Gamma(z+1) .
$$
若 $tx^2$ 是整数，则
$$
       x D_X(t,x)=q_{\sqrt{t/2}}(X)\,
          B_{tx^2}(\sigma_{\frac12\log(t/2)}X).
$$
对任意 $0<\alpha<1/3$，有
$$
 \boxed{\qquad
       p_X(x)\le D_X(u,x)+C_{\alpha,J}u^{-\alpha},\qquad
       D_X(u,x)\le D_X(t,x)+C_{\alpha,J}t^{-\alpha}
                       \quad(u\ge t\gg1).\qquad}                    \tag{2}
$$
常数同样对 $X$ 一致。注意 $u$ 可任意大，且右边是单个阶数。正误差虽小，此处没有给出绝对误差的幂界。

## 2　先在所有切线上取得统一的薄窗上界

用单轨谱稿 (5)–(8)。固定 $U\Subset(0,\infty)$，任取 $j\ge0$，有
$$
 \|\mathbf1_{\Lambda/t\in U}\partial_{\log t}^j R_t\|\le C_{U,j},
              \qquad e_t\le C_U .                                    \tag{3}
$$
这里及以下所有有限窗可取稍大的缓冲段。说明一致性。12 [临界边全核][edge]中 $O_s(z)$ 的实边模平方为 $g_X(s+b^2)$，磁滑动和单位归一给出 $0<s\le1$ 时
$\log^+ g_X(s+b^2)\le C(1+\log(1+|b|))$。由外函数的 Poisson 公式，$O_s$ 在开半面内紧集有共同上界。故单轨谱稿第 2 节的复圆盘法给第一式，且直接取 $z=i(1/2-1/t)$ 得 $P_t(e^{-2m^2})\le C$。将一阶界代入该稿 (5) 得第二式。这里用不到 $e_t\to0$ 一致。

凡 $I\subset U$ 长度为 $\ell\ge t^{-1/2}$，有
$$
                      P_t(I)\le C_U\ell .                              \tag{4}
$$
取 $v$ 为支于稍宽区间的非负光滑函数，在 $I$ 上为 $1/\ell$，总积分有界。仿单轨谱稿 (9) 取其减去同积分固定模板后的原函数再除 $m$，支于稍大的正紧段，范数 $O(1)$、导数 $O(1/\ell)$。在该稿 (8) 只用 (3) 即得 $P_t(v)\le C_U$。较宽区间也可直接用固定段的总质量界。

还可在同一长度段内估计固定 $\Lambda$ 下的导数。对任意 $0<\epsilon<1/2$，
$$
        \|\mathbf1_{\Lambda/t\in I}\dot R_t\|\le C_{U,\epsilon}
                          \ell^{1/2-\epsilon}.                         \tag{5}
$$
令 $L$ 为这里固定的长度投影，$v(w)=L R_{te^w}$。在小实段上 $\|v(w)\|\le C\sqrt\ell$，由 (4) 把动窗换成 $e^{-w}I$ 即可，若长度稍小于门槛，扩宽常数倍。由 (3) 任一固定高阶导数有界。取 $j>1/(2\epsilon)$，用 $0,h,\ldots,(j-1)h$ 插值求一阶导数，代 Taylor 式得 $\|v'(0)\|\le C_j(\sqrt\ell/h+h^{j-1})$。取 $h=\ell^{1/(2j)}$ 乘足够小的固定常数即可。

## 3　把窗的运动吸入正能量

固定 $t\le u\le 2t$，记 $s=t e^v$，$0\le v\le V=\log(u/t)$，以下点表示 $v$ 导数。若 $f_s\ge0$ 是支于固定正紧段的光滑密度，按
$$
      \dot f_s=-(a_s f_s)',\qquad g_s=a_s f_s/m,\qquad
                                  |a_s|\le m/2\quad\text{于窗内}
$$
运动，右边撇号按 $m$ 求导。令 $\chi$ 在窗邻域为一。单轨谱稿 (7) 分别对冻结的 $f_s,g_s$ 使用，得
$$
 \begin{split}
 \frac{d}{dv}P_s(f_s)
   &=-s\Re H(\chi R_s,(f_s+g_s)R_s)
                      -P_s(g_s)-2\Re\langle g_sR_s,\dot R_s\rangle\\
   &=-s\|M\sqrt{f_s+g_s}\,R_s\|^2
       +s^{-1}P_s(|(\sqrt{f_s+g_s})'|^2)
                      -P_s(g_s)-2\Re\langle g_sR_s,\dot R_s\rangle .
 \end{split}                                                        \tag{6}
$$
第二行为乘子平方公式，以下选择使平方根光滑。窗的速度不大时，动窗原有的一阶导数恰并入一个仍然非负的能量。单凭 (5) 的冻结窗公式取窄核会损失 $s^{-1}\times s$，因而不能直接在临界宽度上积分。

取 $L=\sqrt{10\log t}$，取非负光滑截断 $\theta$，在 $[-1,1]$ 为一，在 $[-2,2]$ 外为零。取
$$
 \begin{split}
  F_L(z)&=\sqrt{2/\pi}\, e^{-2z^2}\theta(z/L)^2,\qquad
  f_s(m)=r^{-1}F_L((m-x)/r),\\
  r=r(v)&=\min\{\,s^{-1/2}+(c/L)\min(v,V-v),\ t^{-1/3}\,\},\\
  a_s(m)&=(\dot r/r)(m-x).
 \end{split}
$$
$c>0$ 是仅依赖 $J$ 的小常数。于是 $\dot f_s=-(a_s f_s)'$，两端半宽各是对应的 $s^{-1/2}$。窗支在 $|m-x|\le 2Lr$，对充分大 $t$，有 $2L|\dot r|\le4c$，故 $|a_s|\le m/2$。分段使用 (6)，连接点因密度连续无跳跃项。

用 (4) 以 $r$ 为单位分段，Gaussian 及其导数的固定多项式倍均可求和。均匀有
$$
    P_s(|(\sqrt{f_s+g_s})'|^2)\le C_J r^{-2},\qquad
    P_s(|g_s|)\le C_J|\dot r|,\qquad
    \|g_s R_s\|\le C_J|\dot r|/\sqrt r.
$$
第一式里 $\sqrt{1+a_s/m}$ 的导数为 $O_J(1/r)$。第三式配合 (5) 在宽度 $4Lr$ 的窗上给
$$
       |\langle g_s R_s,\dot R_s\rangle|
                    \le C_{J,\epsilon}\sqrt L\,|\dot r|r^{-\epsilon}.
$$
沿 $v$ 积分时，$r$ 先升后降，中间可有平台。因此
$$
    \int_0^V\frac{dv}{s r^2}
       \le C_J(t^{-1/3}+Lt^{-1/2}),\qquad
    \int_0^V|\dot r|r^{-\epsilon}\,dv
       \le C_\epsilon t^{-(1-\epsilon)/3}.
$$
第一式平台上直接估计，余下两段用
$r\ge (2t)^{-1/2}+(c/L)\min(v,V-v)$。由 (6)，对每个 $\alpha<1/3$ 选充分小的 $\epsilon$，得到
$$
    P_u(f_u)-P_t(f_t)
       =-\int_0^V s\|M\sqrt{f_s+g_s}\,R_s\|^2\,dv+O_{\alpha,J}(t^{-\alpha}).
                                                                    \tag{7}
$$

## 4　还原单个阶数

$s=t,u$ 时，$P_s(f_s)=D_X(s,x)+O_J(t^{-1/2})$。事实上在 $z=\sqrt s(m-x)$ 且 $|z|\le 2L$ 上，由 Stirling 和对数的 Taylor 公式有
$$
   2sx k_{sx^2}(sm^2)=\sqrt{2s/\pi}\,e^{-2z^2}
               \big(1+O_J((1+|z|^3)/\sqrt s)\big).
$$
积分误差用 (4) 按 $z$ 的单位段求和。$|z|>L$ 用单轨谱稿第 4 节的 $\sqrt s\, e^{-z^2}$ 上界，离开 $J$ 的固定缓冲段再用 $P_s(e^{-2m^2})\le C$。此估计也适用于非整数阶。

故 (7) 给出 (2) 的第二式，先对 $u\le2t$，再按连续二倍段及末段求和，误差为收敛几何级数。$D_X(s,x)\to p_X(x)$ 对每个 $X$ 成立，由单轨谱稿 (2) 和同一 Gaussian 估计即可。令右端比较的终点趋无穷得 (2) 第一式。特别在任何按至少固定倍数增长的采样上 $D_X$ 的总变差有限，且沿二倍段 (7) 中动窗图能量的总积分有限。

最后取 $x=1/\sqrt2$、$t=2n$、$u=2k$。任给 $Y$，令 $X=\sigma_{-\frac12\log n}Y$。用伸缩乘法关系 $q_{ab}(X)=q_a(X)q_b(\sigma_{\log a}X)$，将 (2) 第二式乘 $x/q_{\sqrt n}(X)$。磁滑动界给 $1/q_{\sqrt n}(X)\le C n^{\delta_+}$。选择 $\alpha=\gamma+\delta_+$ 即得 (1)。

**未闭合处。** (1) 的 $k$ 与伸缩倍数绑定。即使固定场也有 $B_n$ 随 $n$ 增长，恰由 $q_{\sqrt{k/n}}$ 补偿。要用这个方向证明 C，仍需比较沿同一条轨道变化的真长度阶数和固定的磁观测。单轨谱稿 (4) 的持久亏损与 (1) 方向相容。这里没有把动阶量的有限正变差推为固定阶的收敛。

[edge]: ../../20261212-ising-12-scale-flow/cone/edge.md
