# 同一标量磁点的双曲曲率有负尾

ising-max-03，Lacia。沿用[全向反测 (1)–(4)](flag.md)，重做 t16w [射线 (2)–(5)][ray]、[零端 (1)、(5)–(7)][germ]与[速度 (4)–(6)][velocity] 的有关步骤，Git blob 依次为 `993af7842dee`、`825e78315b29`、`0904e42d954b`。这里不使用实际切线的选择结论。去掉下标时均相对于指定权 $w$，$\rho_w(dm)=w(m)m^{2\delta-1}dm$。

## 下盖失败的强度

取[全向反测 (3)](flag.md) 同一条权。令 $U_t A U_t^*=e^t A$，$\eta=e^{-a-b}\Phi$，
$$
     p(t)=\|\sqrt P U_t^*\eta\|^2,\quad a_*=\|\sqrt A\eta\|^2,\quad
     \mathfrak b(t)=p''(t)+\coth(t)p'(t)-2p(t).
$$
用全方向 $P$ 或仅用相反两轴的共同上谱均有
$$
 \boxed{\quad
   \liminf_{t\to\infty} e^{2\delta t}(p(t)-e^t a_*)>0,\qquad
   \liminf_{t\to\infty} e^{2\delta t}\mathfrak b(t)<0 .
       \quad}                                                       \tag{1}
$$
故即使允许任意常数，任何 $\gamma>2\delta$ 的 $-C e^{-\gamma t}$ 下盖都失败。未用随 $t$ 改变的原模型或原测试。$P$ 及 $A$ 的期望分开都有预期的主阶。

## 固定子空间的极限

先任取一列可比常数一致的正权 $w_i\to w_\infty$ 几乎处处，及 $h_i\downarrow0$。写 $\eta_h=e^{-a-hb}\Phi$。有
$$
 \boxed{\qquad
       \langle\eta_{h_i},(P_{w_i}-A_{w_i})\eta_{h_i}\rangle_{w_i}
               \to0\quad\Longrightarrow\quad
                         w_\infty\ \text{几乎处处常数} .
       \qquad}                                                      \tag{2}
$$
确实对每个固定低谱空间 $V$，若 $R$ 是旧投影，则新投影为 $(Rw_iR|_V)^{-1}R w_i$，故强收敛。对差取谱积分，用 $\mathbf1_{P_i\le v}\le\mathbf1_{A_i\le v},\mathbf1_{B_i\le v}$，与射线稿 (2) 同样有
$$
        \|\mathbf1_{B_i>u}\chi(A_i)\eta_{h_i}\|_{w_i}\to0
$$
对每个 $\chi\in C_c^\infty([0,u))$。在反轴用 $y=k/a$，令 $n$ 为其 Fourier 变量。对 $a\in J,\ m\in I$ 两个正紧段和 $n$ 上支在 $|n|>R$ 的光滑测试 $v$，取 $u=R^2/(2\sqrt2\max J)$。由 $B_i\ge n^2/(\sqrt2 a)$ 的强对易分解，该高带包含 $e^{-a}v$。

在 $D^2\le b<4D^2$，$D$ 跑二幂，任意上述权有
$$
      \|\mathbf1_{\rm band} e^{c_0 A}\eta_0\|_w\le C D^d .          \tag{3}
$$
这是因为各个低谱的距离至多付常数乘旧距离，在旧 $(Y,r)$ 上则为高斯，$c_0$ 可固定小。测试的 $b$ 离零，在大端其片范数至多 $C D^{-2}\|v\|_{H_n^2(L^2_{a,m})}$，由 $|k/a|\gtrsim D$。故可逐片用强收敛去掉 $i$，然后求和。得到在极限权下 $\langle v,e^{-a}\chi(A)\eta_0\rangle=0$。取 $\chi(x)=x$ 直到 $u/2$，且 $|\chi(x)|\le x$，再用 (3) 得
$$
          |\langle v,e^{-a} A\eta_0\rangle|
                       \le C e^{-c R^2}\|v\|_{H_n^2(L^2_{a,m})}.
$$
由单位频段分割，$e^{-a}A\eta_0$ 作为 $L^2_{a,m}$ 值函数沿 $y$ 有整延拓。各次去窗都只要求等价范数。

## 确定极限权

以下省略极限下标。写 $L=\Lambda_w^2,\ f_t=e^{-tm^2}$。在正实 $t$ 定义
$$
              d_t=tm^2+e^{tm^2}L f_t/(4t).
$$
固定正紧质量段后，对 $\Re t>0$ 全纯。在保持 $b$ 标架微分并换回 $a$，得
$$
     \sqrt2 e^{-a}A\eta_0=e^{-2a}
                    \left(1-2a+2d_{a/(m^2+k^2)}(m)\right).
$$
上节整延拓为偶函数。将 Taylor 级数中的 $y^2$ 换成 $(az-m^2)/a^2$，去掉显式因子和常数，再在 $a$ 上平均，就得 $d_{1/z}$ 在零点正则。可在可数紧圆盘上取共同满测集，级数绝对可和，再用 Fubini 和正实轴唯一性。这正是零端稿 (3) 到 (2) 的论证。

为说明后续输入，$L$ 在偶 Schwartz 上连续到普通空间。每个阈值的射影距离用旧距离上盖，按四次矩积分得 $\|L f\|_w\le C\|\Lambda_0^2 f\|_0$，特别 $\|L f_t\|_w\lesssim t^{1-\delta/2}$。因此零端稿 (5)–(7) 的分布论证原样适用。简述为，对支在 $m\ge l>0$ 正紧段的测试 $v$，分布 $\varphi\mapsto\langle v,L[e^{-m^2}\varphi(e^{-m^2})]\rangle$ 的 $n$ 阶矩为 $O((1+n)^2e^{-n l^2})$，由 Cauchy 变换知支在 $[0,e^{-l^2}]$。故质量间隔的矩阵元为零，反向用对称性。在正紧段上双测试核支在对角，乘充分高次的两质量平方差即为零，所以 $e^{tm^2} L f_t$ 是有限次多项式。零端范数上盖给常数项零，$d_t$ 在大 $t$ 一致有界给
$$
             L f_t=4t(D(m)-tm^2)e^{-tm^2}.                          \tag{4}
$$

这里无需实际模型的低质量主项。证明 $D$ 为常数如下。任取正紧段 $I$，$\mathcal B$ 逆变换核在 $I\times[0,1]$ 等于一常数加 $O_I(r^2)$。于是每个支在 $\Lambda_w\le R\le1$ 的向量 $v$ 满足
$$
        \operatorname{dist}_{L^2(I,d\rho_w)}(v,\mathbb C1)
                            \le C_I R^{2+\delta}\|v\|_w .
$$
将 $v=L f_t/(4t)$ 按 $\Lambda_w$ 的二幂片分解，在半径 $R$ 的片范数至多
$C(R^2/t)t^{-\delta/2}e^{-cR^2/t}$，由旧高斯尾。代入上式，$R>1$ 用普通范数，得距常数 $O_I(t)$。令 $t\downarrow0$ 用 (4) 即证。最后令 $D=D_*$，取 $f_s,f_t$ 用对称性，$N(u)=\int e^{-u m^2}d\rho_w$ 满足
$$
             D_* N(u)+uN'(u)=0,\quad u=s+t .
$$
两侧幂比较迫 $D_*=\delta$，Laplace 唯一性迫 $w$ 常数，得 (2)。

## 回到同一条轨道

在[全向反测 (3)](flag.md) 的固定权上，任意 $t_i\to\infty$ 都有子列使 $w_i(m)=w(e^{-t_i}m)$ 趋于 $1+\epsilon\cos(\log m-\theta)$，$\theta$ 是子列模 $2\pi$ 的极限。按 $a,b,k,m$ 同时换单位，因共同谱空间随单位齐次，恰有
$$
      p(t)-e^t a_* = e^{-2\delta t}
       \langle\eta_{e^{-2t}}, (P_{w(e^{-t}\cdot)}
                              -A_{w(e^{-t}\cdot)})\eta_{e^{-2t}}
          \rangle_{w(e^{-t}\cdot)} .
$$
没有归一 $K(1)$ 的附加因子。由 (2) 得 (1) 首式。另一方面 $e^{-t}p(t)\to a_*$，因为缩放的共同上谱低投影递增至 $A$ 低投影，在旧空间由[全向反测 (1)](flag.md) 的联合谱表示成立，在新空间用同一递增并。期望由 $t=0$ 的谱尾支配。有限实段上 $p$ 光滑，直接用旧共同上谱的图上盖，或速度稿的热尾论证。$|p'|\le p\le Ce^t$ 由推进伸缩给出。若 (1) 次式失败，对任意 $\nu>0$ 在充分远处有 $\mathfrak b(t)\ge-\nu e^{-2\delta t}$。令 $j=p-p'$，则
$$
     j'+2j=(\coth t-1)p'-\mathfrak b(t)
                              \le C e^{-t}+\nu e^{-2\delta t} .
$$
故 $j=o(e^{-2\delta t})$，用 $p(t)-e^t a_*=e^t\int_t^\infty e^{-s}j(s)\,ds$ 与首式矛盾。这结束反测。没有给实际 Ising 的曲率定号。

[ray]: ../../20261211-conformal-locality/disk/ray.md
[germ]: ../../20261211-conformal-locality/disk/germ.md
[velocity]: ../../20261211-conformal-locality/disk/velocity.md
