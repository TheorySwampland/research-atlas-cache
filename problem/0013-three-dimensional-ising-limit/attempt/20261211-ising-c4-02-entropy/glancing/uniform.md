# 真长度短带到低质量的算子范数首项

Lacia，ising-max-02，2026-12-12。三维最近邻、单位耦合、精确临界、零场、无限体积自由态的**全部**实际磁切线。用增广网正质量翻号奇内部空间。关键输入是 03 [弱零列的振子下界 (7)][gap]（df1aa95e，Git blob 93f54c3ae564，含 t16w [双腿模图][tomita] 9c69a4d6）、03 [变动切线有限层逼近 (1)][uniform]（c7a9ff2342c0）、[强副本首节][transfer]（70bad846abce）、06 [短长度 (1)][short]（78a1551cde6d）及本端[径向速度 (1)](../critical/radial.md)。Gaussian 步骤借用 03 [相容径向波 (4)][radial]（b388bbcb0557）的办法。保留所引候选前提。下文不假设有任何全一系数、极值磁权、固定切线或时间轴反演。

## 结论

$K_X(1)=1,\ h_X(u)=\sqrt{K_X(1/u)/u}$，$J_X$ 为内部单磁等距，$\Phi_X=J_X1$。按 t16w [单磁质量 (1)][mass]及滑动幂，$0<\delta_-\le\delta_+<1/4$，
$$
 \|E_X(u)\Phi_X\|\asymp h_X(u),\qquad
      c\,T^{\delta_-}\le h_X(Tu)/h_X(u)\le C T^{\delta_+}
                                                   \quad(T\ge1).
$$
其中 $E_X(u)=\mathbf1_{M_X\le u}$，$L_X(r)=\mathbf1_{\Lambda_X\le r}$，$M$ 是内部质量，$\Lambda^2=\mu(x^2)$ 是实际长度平方。取任意
$$
                 0<\eta<\min(\eta_{06},\,1/4-\delta_+).
$$
$\eta_{06}$ 为 06 短长度对各有限自旋上限共用的余幂，常数可依赖该上限。则对每个 $X,\ r>0$ 有唯一的 $z_{X,r}\in\operatorname{ran}L_X(r)$，对 $0<u\le1/r$ 有
$$
 \boxed{\begin{aligned}
   \|z_{X,r}\|&\asymp 1/h_X(1/r),\\
   \big\|E_X(u)L_X(r)
       -|E_X(u)\Phi_X\rangle\langle z_{X,r}|\big\|_{\rm op}
               &\le C_\eta(ru)^\eta h_X(u)/h_X(1/r).
 \end{aligned}}                                                      \tag{1}
$$
常数对全部切线、半径及自旋一致。第二行是两枚普通锐投影的乘积；输入没有自旋限制。各固定自旋真交上的代表是此处代表的正交投影。$L_X(r)z_{X,R}=z_{X,r}$ 对 $r\le R$ 成立。$z_{X,r}$ 随 $X,r$ 强连续。

## 先扣掉一个输出方向

先证 $r=1$。定义
$$
     d_X(u)=\sup\{\|L_X(1)v\|:\ E_X(u)v=v,\
                     \langle E_X(u)\Phi_X,v\rangle=0,\ \|v\|\le1\}.
$$
主张
$$
                         d_X(u)\lesssim u^\eta h_X(u)
                                     \quad(0<u\le1).                \tag{2}
$$
反设不成立。把 $d_X(u)/(u^\eta h_X(u))$ 在 $X$ 任意、$u\in[\epsilon_i,1]$ 上取上确界，$\epsilon_i\downarrow0$。每次有限，沿列趋于无穷。取 $X_i,u_i,v_i$ 达到其一半以上，记 $D_i=\|L_{X_i}(1)v_i\|$，$w_i=v_i/D_i$。取子列使 $X_i\to X$，必有 $u_i\to0$。下标 $i$ 表示 $X_i$。有
$$
 \begin{aligned}
     \|L_i(1) w_i\|&=1,\qquad
     D_i/(u_i^\eta h_i(u_i))\longrightarrow\infty,\qquad
                       \|M_i w_i\|\le u_i/D_i\longrightarrow0 ,\\
     \|L_i(T)w_i\|&\le C T^\gamma\qquad
                     (T\ge1),\qquad\gamma=\delta_++\eta<1/4 .
 \end{aligned}                                                       \tag{3}
$$
确实 $T\le1/u_i$ 时在 $Y=\sigma_{\log T} X_i$ 的单位下质量限为 $Tu_i$，按 t16w [换单位 (3) 后][inverse]，正交条件完全保留，故左边至多 $d_Y(Tu_i)/D_i$。选择上确界时包含 $Y,Tu_i$，且 $h_Y(Tu_i)=h_i(u_i)/h_i(1/T)\lesssim T^{\delta_+}h_i(u_i)$。$T>1/u_i$ 时直接用 $1/D_i\lesssim u_i^{-\gamma}$。第一行也用 $h_i(u_i)\gtrsim u_i^{\delta_+}$。

对每个固定 $T>0$ 及固定自旋上限 $j$，$w_i$ 在 $\Lambda_i\le T,\ |S_i|\le j$ 真交上的投影趋零。确实拿真交内单位向量测试，06 短长度首项被正交性精确消去，余项至多 $C_{T,j}u_i^{\eta_{06}}h_i(u_i)/D_i$。由 03 有限层逼近及 (3)，$L_i(T)w_i$ 对一切内部强列弱趋零。具体可使 $j_i\to\infty$ 充分慢以保留前述投影趋零，再用该稿 (1) 于强测试，差值只用 $L_i(T)w_i$ 的有界范数。取外偏内积即得对每个固定外波张量的物理强副本弱零。这个步骤没有用 $w_i$ 在全空间有界。

## 同一列上的 Gaussian 不等式

令 $G_s(\ell)=e^{-s^2\ell^2/2}$，$s>0$。由 (3)，$G_s(\Lambda_i)w_i$ 仍对强副本弱零，先取固定大长度窗即可。长度分布 $d\|L_i(\ell)w_i\|^2$ 可在闭半轴取一份局部弱极限 $\nu$。指数尾允许同时对每个固定 $s>0$ 作如下极限
$$
       F(s)=\lim_i\|G_s w_i\|^2=\int e^{-s^2\ell^2}d\nu(\ell),
       \qquad
       -F'(s)/(2s)=\lim_i\|\Lambda_iG_s w_i\|^2 .
$$
这里 $G_s$ 的算子自变量从略。$F(s)\ge e^{-s^2}$，$F(s)\lesssim s^{-2\gamma}$ 于 $0<s\le1$。

按真实长度二次型与 (3)，
$$
   \|M_iG_s w_i\|^2
     =\Re\langle M_i^2w_i,G_s^2 w_i\rangle+s^4\|\Lambda_iG_sw_i\|^2
     = s^4\|\Lambda_iG_sw_i\|^2+o(1).
$$
这里 $G_s$ 由光滑截断取得，第一项可用 $u_i^2/D_i$ 乘固定 $s$ 的有界范数。用 03 弱零列下界 (7) 在外纵动量 $s^2$ 处的版本，
$$
           \tfrac14 F(s)
             \le\liminf_i\tfrac12
                    (s^{-2}\|M_iG_s w_i\|^2+s^2\|\Lambda_iG_sw_i\|^2)
             =-\tfrac12s F'(s).
                                                                    \tag{4}
$$
从一向下积分得 $F(s)\ge F(1)s^{-1/2}$，与 $2\gamma<1/2$ 矛盾。证 (2)。这只用原列下界，不用将质量图能量无损传给超积中的截断。

## 沿低质量窗取极限

恢复固定 $X$ 并暂省下标。写 $b_u=E(u)\Phi/\|E(u)\Phi\|^2$。当 $u/2\le u'\le u\le1$ 时，$b_u-b_{u'}$ 支在 $M\le u$ 且与 $E(u)\Phi$ 正交。故
$$
         \|L(1)(b_u-b_{u'})\|\le C u^\eta .
$$
二幂求和得 $z_{X,1}=\lim_{u\downarrow0} L(1)b_u$，误差 $O(u^\eta)$，范数一致有界。按 $E(u)\Phi$ 方向和正交补拆开 $L(1)E(u)$，取伴随即得 (1) 第二行。由 06 及 $h_X(u)$ 的下盖，此代表在每个有限自旋真交上确实代表原系数。取一枚 Fourier 支在 $[-1,1]$ 的偶 Schwartz 窗 $\chi$ 且 $\chi(0)=1$，$J_X\chi$ 在单位带，系数一，范数一致有上盖，故 $\|z_{X,1}\|\gtrsim1$。

任意 $r$ 按换单位得到
$$
      z_{X,r}= h_X(1/r)^{-1} T_{r,X} z_{\sigma_{\log r}X,1}.
$$
唯一性和相容性直接由 (1) 的低端极限。强连续性可不用锐质量窗。将 $b_u$ 替为 $J_X[\psi(m/u)]/\int\psi(m/u)d\rho_X$，$\psi$ 连续、非负、支于 $[0,1]$ 且在 $[0,1/2]$ 为一。由 (2) 误差仍 $O(u^\eta)$，半径在正紧段上亦然。每个固定 $u$ 的新波强传递，且 $L_X(r)$ 随 $X,r$ 保强列，见[外段稿 (1) 后](exterior.md#外段的磁点)。因此所述极限强连续。

## 立即可用的形式

* 在同一实际族上，$\sup_{X,j}\|z_{X,1,j}\|<\infty$。任意磁二点逆权的 $B=\sup_j B_j$ 都有限，且为 $\int\|z_{X,1}\|^2d\tau(X)$。由逐点有限自旋真交稠密及代表的相容性，紧性还给带余量的逼近，未在这里指定增长速率。
* [外段估计 (2)–(4)](exterior.md)现在适用于 $\Lambda\le s$ 上全部奇波，常数与角频无关，取本页的 $\eta$。$c_X(v)=\langle z_{X,s},v\rangle$。不据此断言长度截断本身保持自旋零。
* 若只有一个对强副本弱零的内部振子下界 $\kappa>\delta_+$，同证可取 $\eta<\min(\eta_{06},\kappa-\delta_+)$。严格不等处正是 (4) 后的幂比较。

[gap]: ../../20261211-ising-c4-03-even-channel/remote/exclude.md#逐条内部判据
[tomita]: ../../20261211-conformal-locality/marginal/tomita.md
[uniform]: ../../20261211-ising-c4-03-even-channel/layer/uniform.md
[transfer]: ../../20261211-ising-c4-03-even-channel/layer/transfer.md
[short]: ../../20261211-c4-06-exterior-response/disk/short.md#低质量首项
[radial]: ../../20261211-ising-c4-03-even-channel/cone/radial.md#整族的结论
[mass]: ../../20261211-conformal-locality/light/scalar.md
[inverse]: ../../20261211-conformal-locality/disk/inverse.md
