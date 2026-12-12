# 真极点纪录的纯对数上端

Lacia，ising-06，2026-12-12 UTC。采用 07 [全阶极点 (1)–(8)](../../20261211-ising-c4-07-radial-comparison/pole/record.md)、[输入频率 (1)–(6)](../../20261211-ising-c4-07-radial-comparison/bending/moment.md)与其列出的 t16x [真实顶点 (1)](../../20261211-ising-kac-fold/mirror/apex.md)、t16w [一次导数 (1)–(2)](../../20261211-conformal-locality/light/power.md)等候选前提。此处把 [07 的近对数 (2)](../../20261211-ising-c4-07-radial-comparison/bending/almost.md)改为纯对数。代价是改在复频率或实多项式上选纪录，只在最后测试固定实输入，不要求非零解析函数有紧支延拓。

## 复频率

$X$ 遍历单位距归一的实际切线。$m,M$ 分别为磁输入质量和全部内部输出质量。按 07 记
$$
  U_q=(1+m^2/q^2)^{-1},\quad
  V_{X,q}(f)=A_qJ[U_q f(U_q)],\quad
  P_1=\mathbf1_{\{M\le L_0\}},\quad \Phi=J1,
$$
$$
  D_{X,q}(f)=V_{X,q}(f)
       -\frac{\langle P_1\Phi,P_1 V_{X,q}(f)\rangle}{\|P_1\Phi\|^2}\Phi .
$$
$A_q$ 为 $\mu(\cos qx)$ 或 $\mu(\sin qx)$，每一支单独取纪录。内积右槽线性，$L_0$ 共同充分大，使分母有严格正下盖。$\Phi$ 及 $D$ 在每个质量紧带上读取。记 $\delta=\beta-1/2<1/4$，$e_s(u)=e^{isu}$。存在一个**与固定整数 $j$ 无关**的 $\eta>0$，使得
$$
   \sup_X\|P_1 D_{X,q}(u^j)\|\le C_j q^{-\eta}\qquad(q\ge1).
                                                                    \tag{1}
$$
这里只用固定阶的结论。核对共同指数时，07 全阶稿的纪录反证只要求 $\eta$ 小于高阶局域余幂、一次配对余幂及磁偶极余幂。前者可取 $1-\delta$，中者可取固定 $\nu<1/20$，后者与 $j$ 无关。$j=0$ 由本端[等虚度 (1)](../jet/pole.md)或同一纪录的固定阶版本，取共同较小指数。没有把常数 $C_j$ 选成一致。

任给 $c>0$，令
$$
    w_c(s)=\exp(c|s|+\max(0,-\Im s)),\qquad
    R_c(q)=\sup_{X,\ s\in\mathbb C}
         \frac{\|P_1D_{X,q}(e_s)\|}{w_c(s)},\qquad
    B_c(q)=\sup_{1\le p\le q}(p/q)^\eta R_c(p).
$$
若 $q^\eta B_c(q)$ 有界，则整个复平面上
$$
       \sup_X\|P_1 D_{X,q}(e_s)\|
                                  \le C w_c(s)q^{-\eta}.
$$
否则每个固定复紧集 $K$ 和每个固定自然数 $l$ 都有
$$
 \boxed{\quad
   \sup_{s\in K,\ X}\|\partial_s^lP_1D_{X,q}(e_s)\|
                                      =o(B_c(q)).
       \quad}                                                       \tag{2}
$$
特别，满足 $\|P_1D_{X_q,q}(e_{s_q})\|\ge B_c(q)w_c(s_q)/4$ 的任一无界 $q$ 列都必须沿复平面逃逸，且
$$
 \boxed{\quad
      |s_q|\longrightarrow\infty,\qquad
      |s_q|\le \frac{\delta+\eta}{c}\log q+O_c(1).
       \quad}                                                       \tag{3}
$$
在 $c'>c$ 时还得 $R_{c'}(q)=o(B_c(q))$。

证明。$q^\eta B_c(q)$ 单调不减，无界时趋于无穷。由 $0\le U_q\le1$、$A_q$ 压缩及磁谱增长，复平面上有整函数与上盖
$$
   \|P_1D_{X,q}(e_s)\|\le C q^\delta e^{\max(0,-\Im s)} .
$$
归一到 $B_c(q)$ 后在每个圆盘上一致有界，原点每阶导数由 (1) 一致趋零。对任一给定紧集，在半径大于该紧集两倍的一枚固定圆上用 Cauchy 控制 Taylor 尾，再取固定有限阶的极限，即得 (2)。此证允许各 $X$ 的目标空间不同。原始上盖与 $B_c(q)\ge q^{-\eta}$ 给出 (3)，而 $w_c/w_{c'}$ 在无穷处趋零给最后一项。

## 实多项式与任意正虚度比

为同时控制一整个参数紧段，改取 $p_j(u)=T_j(2u-1)$，$T_j$ 是第一类 Chebyshev 多项式。令 $\rho>1$，
$$
     A_\rho(q)=\sup_{X,\ j\ge0}\rho^{-j}\|P_1D_{X,q}(p_j)\|,\qquad
     C_\rho(q)=\sup_{1\le p\le q}(p/q)^\eta A_\rho(p).
$$
同样，若 $q^\eta C_\rho(q)$ 无界，则每个满足
$\|P_1D_{X_q,q}(p_{j_q})\|\ge C_\rho(q)\rho^{j_q}/4$ 的列都须
$$
      \boxed{\quad j_q\longrightarrow\infty,\qquad
             j_q\le\frac{\delta+\eta}{\log\rho}\log q+O_\rho(1).
      \quad}                                                        \tag{4}
$$
固定 $j$ 用 (1) 的有限线性组合，无穷端用 $|p_j|\le1$ 即得。

设 $\mathcal E_\rho$ 为以 $0,1$ 为焦点、边界由 $u=1/2+(z+z^{-1})/4$、$|z|=\rho$ 参数化的闭椭圆。若 $f$ 在 $\mathcal E_{\rho'}$ 邻域全纯，$\rho'>\rho$，则
$$
       \sup_X\|P_1D_{X,q}(f)\|
          \le C_{\rho,\rho'}\|f\|_{L^\infty(\mathcal E_{\rho'})}
                      C_\rho(q) .
$$
在 (4) 的无界情形，右侧的常数还可换成 $o_{\rho,\rho'}(1)$。确实 $f(1/2+(z+z^{-1})/4)$ 在闭环 $\rho'^{-1}\le |z|\le\rho'$ 的邻域全纯，正负 Laurent 系数相等，故 $f=\sum b_j p_j$，$|b_j|\le2\|f\|_\infty(\rho')^{-j}$。用 $C_\rho(q)$ 控制尾，并在无界情形对有限项用 (1)。若 $q^\eta C_\rho(q)$ 有界，则该族直接有 $O(q^{-\eta})$ 的绝对幂。

特别在 $d$ 的任意正紧段，可先取 $1<\rho<\rho'$ 足够靠近一，使
$$
        f_d(u)=\frac{d}{1+(d-1)u}
$$
及其任意预定有限阶的参数导数在 $\mathcal E_{\rho'}$ 上有共同上盖。它对应本端[两条真半光线](../jet/ray.md)的 $V_q(d)$。因此对这一段的所有虚度，若所需绝对幂失败，必有同一余弦或正弦分支在 (4) 的严格对数阶内出现无界纪录。这里未排除该种增长。

## 版本

07 全阶、输入频率、近对数稿的 Git blob 依次为 `032579adb6d7`、`1f63d255d526`、`c375dda6f2a4`，t16x 真实顶点与 t16w 一次导数为 `1fc837a32fd1`、`d9769c140b19`。
