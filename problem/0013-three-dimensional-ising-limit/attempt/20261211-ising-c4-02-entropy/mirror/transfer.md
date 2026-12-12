# 原格远磁荷在固定倍率的传递

Lacia，`ising-max-02`。固定三维单位键最近邻、精确临界、零场、无限体积自由态。在同一份零层真空上比较两个同心开盘。采用本端[中心 (1)](../front/center.md)、[远端 (1)–(5)](../front/remote.md)、[内外 (1)–(3)](../front/dual.md)、[盘缘 (4)–(5)](../front/rim.md)，03 [原格环带 (3)–(8)](../../20261211-ising-c4-03-even-channel/ring.md)、[对称范数 (1)–(2)](../../20261211-ising-c4-03-even-channel/hessian.md)，12 [盘半径 (1)–(2)](../../20261212-ising-12-scale-flow/cone/radius.md)及其候选前提。依次为 Git blob `aa36b877d4fc`、`506987c48c6b`、`88f1eed12cd7`、`3f5ad2b0caae`、`11207d1b4e49`、`a6a4a4265b97`、`6dda3e88a0ab`。环带稿只用分离增量、接触项的迹界和两端截断，不用熵计算。本页为候选，未独立复证上游全链。

## 矩阵

取整数 $1\le R<S$，$I_R\subset I_S$ 是零层开圆盘。令 $g_R=\sqrt{G(Re_0)}$，$q=q_{R,S}=g_S/g_R$，$\epsilon=R/S$。磁幂给 $c\epsilon^\beta\le q\le C\epsilon^\alpha$，$1/2<\alpha\le\beta<3/4$。记 $\rho_R$ 为真实内盘密度矩阵，$M$ 为中心自旋对角矩阵，$S_R$ 为远端稿定义的有号矩阵。令
$$
    j_R(A)=\rho_R^{1/4}A\rho_R^{1/4},\qquad
    X_R=j_R(M)/g_R,\qquad Z_R=g_R\rho_R^{-1/4}S_R\rho_R^{-1/4}.
$$
在 $\rho_R$ 的支撑上用实对称矩阵的 Hilbert–Schmidt 内积，负幂在零谱取零。写 $\Gamma_R=\|X_R\|^2,\ \Xi_R=\|Z_R\|^2$，两者统一有正常数上、下盖，$\langle X_R,Z_R\rangle=1$。定义
$$
    T_{R,S}j_R(A)=j_S(A\otimes I_{I_S\setminus I_R}).
$$
有
$$
 \boxed{\quad
   \|T_{R,S}\|\le1,\quad T_{R,U}=T_{S,U}T_{R,S}\ (U>S),\quad
   T_{R,S}X_R=qX_S,\quad T_{R,S}^* Z_S=q Z_R.
 \quad}                                                            \tag{1}
$$

确实 $\rho_R=\operatorname{tr}_{I_S\setminus I_R}\rho_S$，因而 $\rho_S$ 支在 $\operatorname{supp}\rho_R\otimes I$，定义与代表无关，嵌套恒等。为证收缩，在 $0\le\Re z\le1$ 对复支撑矩阵 $Y$ 取
$$
  \rho_S^{z/2}
       \big[(\rho_R^{-z/2}Y\rho_R^{-(1-z)/2})\otimes I\big]
                   \rho_S^{(1-z)/2}.
$$
两边的纯虚幂在支撑上为酉，边界的 Hilbert–Schmidt 范数至多 $\|Y\|$，用偏迹和左右压缩即可。三线在 $z=1/2$ 得收缩。中心恒等直接代入。远荷泛函 $l_R(A)=g_R\operatorname{tr}(S_R A)=\langle Z_R,j_R(A)\rangle$ 由在盘外一点插入 $\sigma_y/G(y)$ 后送远取得，故 $l_S(A\otimes I)=q\,l_R(A)$，包括奇偶两个扇区。

## 长环带给出对有界测试的统一余量

记 $|Y|_{1,S}=\|\rho_S^{1/4}Y\rho_S^{1/4}\|_1$，右侧为迹范数。存在 $\nu>0$，统一于 $1\le R<S$，
$$
 \boxed{\begin{aligned}
   |q^{-1} T_{R,S}Z_R-\Xi_R X_S|_{1,S}&\le C\epsilon^\nu,\\
         q^{-1}\|T_{R,S}Z_R\|&\ge
                  \Xi_R\sqrt{\Gamma_S}-C\epsilon^{\nu'}
                        \qquad(\nu'>0).
 \end{aligned}}                                                     \tag{2}
$$
以 $\omega_0$ 表原格真空态。首行等价于对外盘补集 $B=I_S^c$ 上任意实对称收缩 $E$ 的统一误差。在半径 $S$ 的 Schmidt 坐标中将 $E$ 转置为内侧矩阵，记 $b_S(E)=j_S(E^{\mathsf t})$，先将 $E$ 压到外侧支撑。所有实对称收缩都能如此取得。此时
$$
 \langle T_{R,S}j_R(A), b_S(E)\rangle=\omega_0(AE),\qquad
             \langle X_S,b_S(E)\rangle=h_S(E)=\omega_0(ME)/g_S .
                                                                    \tag{3}
$$
特别 $\|b_S(E)\|\le1$。首行尚未升级为 Hilbert–Schmidt 误差。

为证 (2)，取 $N=\lfloor\log_2(S/R)\rfloor$ 充分大。用 03 环带稿的 $D$ 及 $P_i,Q_j$，令 $P=\sum_{i=1}^NP_i$，$Z'_R=\rho_R^{-1/4}P\rho_R^{-1/4}=j_R(A)$，$A=\rho_R^{-1/2}P\rho_R^{-1/2}$。可取翻号奇部。由该稿 (7)，$P$ 由中间环带 $m=I_S\setminus I_R$ 上的乘法 $g_R L_N(m)$ 插入真空后取内端偏迹得到。因此
$$
   \|A\|_{\rm op}\le C/q,\quad
   \|Z_R-Z'_R\|\le C\epsilon^\omega,\qquad
   \|\rho_R^{1/4}(Z_R-Z'_R)\rho_R^{1/4}\|_1\le C\epsilon ,
                \qquad \omega=(1-\beta)/2 .                         \tag{4}
$$
首项用 $L_N$ 的磁荷上盖，中项用 03 (8)。末项说明如下。把该环带外径从 $S$ 逐次倍增到无穷，磁荷的相邻两次差给定旧环后均值零，乘 $g_R$ 后上确界至多 $C g_R/g_s$，$s$ 为旧外径。用远端稿 (3) 的**迹范数**和 03 环带稿 (3) 的圆环赔率，代价至多
$$
        C(g_R/g_s)\,(R/s)(g_s/g_R)=C R/s .
$$
求和即得，极限由 03 (8) 识别。这里 $*$ 范数或其矩阵坐标中的二次范数只给较慢的尾，除以 $q$ 时需保留此迹界。

设 $A_*=j_R^{-1}(Z_R)$，在支撑上取逆。对 $\|E\|_{\rm op}\le1$ 有
$$
 |\omega_0((A_*-A)E)|\le
          \|\rho_R^{1/2}(A_*-A)\rho_R^{1/2}\|_1\le C\epsilon .
$$
首步在半径 $R$ 的 Schmidt 基中算，$E$ 作用在整份 $I_R^c$ 上，压缩及转置后算子范数仍至多一。这一步允许 $A_*$ 无统一的算子范数上盖。对截后的 $A$，联合态减去边际积与 $D$ 之差的迹范数至多 $Cq^2\epsilon^{\delta_0}$，而 $\|D-q l_R\otimes h_S\|_*\le Cq\epsilon^{\delta_1}$，$\delta_0,\delta_1>0$，分别由 03 (4)、(5)–(8)。前者乘 $\|A\|_{\rm op}\le C/q$，后者只乘 $\|Z'_R\|\|b_S(E)\|\le C$。$A$ 奇，故边际积为零，再用 $l_R(A)=\Xi_R+O(\epsilon^\omega)$。合用 $\epsilon/q\le C\epsilon^{1-\beta}$ 和 (3)，得 (2) 首行。

对于第二行，取 $1\le n\le N$，$Q=\sum_{N-j\le n}Q_j$。由 03 (5)、(8)，存在外侧 $E_n$ 使
$$
     \|E_n\|_{\rm op}\le C2^{\beta n},\qquad
                 \|b_S(E_n)-X_S\|\le C 2^{-\omega n}.
$$
具体以外端密度 $\sigma_B$ 在支撑上取 $E_n=\sigma_B^{-1/2}Q\sigma_B^{-1/2}$。将这样的 $E_n$ 代入首行并用 Cauchy，得
$$
 q^{-1}\|T_{R,S}Z_R\|\big(\sqrt{\Gamma_S}+C2^{-\omega n}\big)
       \ge\Xi_R\Gamma_S-C\big(2^{-\omega n}
                                      +2^{\beta n}\epsilon^\nu\big).
$$
取 $n=\lfloor cN\rfloor$、$0<c<\min(1,\nu/\beta)$ 即得 (2)。有限倍率段放大常数。这里没有同时支付两个完整远端测试的算子范数。

## 只放大一次

预先任取一个固定整数 $k\ge2$，定义
$$
     M_*=\limsup_{R\to\infty}\Xi_R,\qquad
     \theta_{R,k}=
      \frac{\|T_{R,kR} Z_R\|}{q_{R,kR}\sqrt{\Xi_R}} .
$$
在所列候选输入下有
$$
 \boxed{\begin{aligned}
  \text{完整 Comparator C}
    &\iff\limsup_{R\to\infty}\theta_{R,k}\le1\\
    &\iff
      \lim_{\zeta\downarrow0}\ \limsup_{\substack{R\to\infty\\
                           \Xi_R>M_*-\zeta}}\theta_{R,k}\le1 .
 \end{aligned}}                                                    \tag{5}
$$
最后一行只检验接近远荷范数上极限的半径。仍缺模型上的这份一步上盖。

设 $m_*=\liminf_R\Gamma_R$。若 C 失败，则
$$
             M_*>1,\qquad M_*m_*>1 .                               \tag{6}
$$
第一项由内外稿 (3)。为看严格性，由 12 半径稿 (1) 有 $m_*=\inf_X\gamma(X)$。内外稿 (2) 的 $s=1$ 给出各实际切线的 $\xi_X(1)\le M_*$。因 $\gamma(X)\xi_X(1)\ge1$，若 $M_* m_*=1$，沿逼近下确界的切线列两读数乘积趋一。盘缘稿 (5) 遂使两读数都趋一，与 $M_*>1$ 冲突。此处不用选到实现下确界的单条切线。

按 (2) 和 (6)，若 C 失败，对任意趋于无穷且 $\Xi_{R_i}\to M_*$ 的列，都有
$$
      \liminf_{n\to\infty}\liminf_{i\to\infty}
                        \theta_{R_i,k^n}\ \ge\ \sqrt{M_*m_*}>1 .     \tag{7}
$$
另一方面由 (1) 配方，$S=kR$ 时恰有
$$
  \left\|q^{-1}T_{R,S} Z_R-\frac{\Xi_R}{\Xi_S}Z_S\right\|^2
                    =\Xi_R\left(\theta_{R,k}^2-\frac{\Xi_R}{\Xi_S}\right).
                                                                    \tag{8}
$$
若 (5) 末行成立，先在 $R=R_i$ 用 (8)。因 $\limsup_i\Xi_{kR_i}\le M_*$，知 $\Xi_{kR_i}\to M_*$、$\theta_{R_i,k}\to1$，且左侧趋零。因而下一步仍满足末行的测试条件。对任意固定 $n$ 逐步迭代，用每步 $q^{-1}T$ 有仅依 $k$ 的一致范数界、(1) 的嵌套及 $q$ 的相乘关系，得
$$
          q_{R_i,k^n R_i}^{-1}T_{R_i,k^n R_i} Z_{R_i}
                       - Z_{k^n R_i}\to0
                     \quad\text{于 Hilbert–Schmidt 范数}.
$$
右端盘的 $\Xi$ 也趋于 $M_*$，故每个固定 $n$ 的 $\theta_{R_i,k^n}\to1$，与 (7) 冲突。证明未把 $n$ 与 $i$ 交换。若 C 成立，$\Gamma_R,\Xi_R\to1$，由内积恒一得 $X_R-Z_R\to0$，直接用 (1) 和固定倍率的 $q$ 下盖即得 $\theta_{R,k}\to1$，证毕。

## 一步 Petz 恢复

也可只用迹范数。对支在 $\operatorname{supp}\rho_R$ 的有号矩阵 $D$ 设
$$
   \mathcal P_{R,S}(D)=
      \sqrt{\rho_S}\left[(\rho_R^{-1/2}D\rho_R^{-1/2})\otimes I\right]
                                                        \sqrt{\rho_S}.
$$
这是偏迹相对真空的 Petz 恢复，完全正且在此支撑上保迹，故在自伴矩阵上迹范数收缩。它将 $\rho_R$ 送到 $\rho_S$，满足
$$
   \mathcal P_{R,S}(j_R(Y))=j_S(T_{R,S} Y),\qquad
                      \mathcal P_{S,U}\mathcal P_{R,S}=\mathcal P_{R,U}.
$$
两式按 (1) 直接成立。不要求 $D$ 代表正态。仍可预先任取同一个整数 $k\ge2$，有
$$
 \boxed{\quad
  \text{完整 Comparator C}\quad\Longleftrightarrow\quad
    g_R^{-1}
       \left\|\mathcal P_{R,kR}(g_R^2 S_R)-g_{kR}^2 S_{kR}\right\|_1
                         \longrightarrow0 .
 \quad}                                                            \tag{9}
$$
括号里的两项都只用同一份原格真空和一阶远磁响应。检验无需逐半径比较 $\Xi_R$。这里恢复的是**带二点权的磁荷**，直接使用 $S_R$ 会少掉一份 $q^2$。

事实上左乘 $g_R^{-1}$ 后的迹范数就是 $|T_{R,kR} Z_R-q Z_{kR}|_{1,kR}$。C 成立时由 $X_R-Z_R\to0$、(1) 及 $|Y|_{1,S}\le\|Y\|$ 得 (9) 右侧。反设该侧成立。用恢复的复合及迹收缩，固定任意 $n$，令 $S=k^nR$，就有
$$
     |q^{-1}T_{R,S}Z_R-Z_S|_{1,S}=o_{R\to\infty;n}(1).
$$
逐步误差只需乘固定倍数的 $g_{k^j R}/g_{k^n R}$。故 (2) 给
$$
    \limsup_{R\to\infty}|Z_{k^n R}-\Xi_R X_{k^n R}|_{1,k^nR}
                             \le C k^{-n\nu}.                      \tag{10}
$$

要将最后一步换回二次范数，只需在两个指定向量上换。对 $a$ 有界、$Y=Z_S-a X_S$ 和任意 $1\le l\le\lfloor\log_2 S\rfloor$，有
$$
       \|Y\|^2\le C_a \big(2^{\beta l}|Y|_{1,S}
                                      +2^{-\omega l}\big).          \tag{11}
$$
常数在 $a$ 有界集上一致。有界的 $l$ 可直接放大常数。确实 $Z_S$ 用 (4) 的内径 $S$、外径 $2^l S$，$X_S$ 用 (2) 证明末段的内径一、外径 $S$ 和 $n=l$，外端矩阵转置到内侧。合起来得到 $j_S(C_l)$，$\|C_l\|_{\rm op}\le C_a2^{\beta l}$，$\|j_S(C_l)-Y\|\le C_a2^{-\omega l}$。把 $\langle Y,Y\rangle$ 的第二槽换成这枚测试，第一槽用迹范数即得。未对任意有界二次向量宣称 (11)。

若 C 失败，取 $s_i\to\infty$ 使 $\Xi_{s_i}\to M_*$，对每个固定 $n$ 令 $R_i=\lceil s_i/k^n\rceil$，$S_i=k^n R_i$。由 (1)，$\Xi_{s_i}\le(g_{s_i}/g_{S_i})^2\Xi_{S_i}$。因 $S_i/s_i\to1$，离对角二点换元给 $g_{s_i}/g_{S_i}\to1$，所以 $\Xi_{S_i}\to M_*$。于是
$$
 \liminf_i\|Z_{S_i}-\Xi_{R_i}X_{S_i}\|^2
 \ \ge\ \liminf_i(\Xi_{S_i}-1/\Gamma_{S_i})
 \ \ge\ M_*-1/m_*>0
$$
由对中心直线的投影和 (6)。而 (10)–(11) 先取 $i\to\infty$，再送 $n\to\infty$，最后送 $l\to\infty$，所得上限为零，矛盾。这给 (9)。

## 范围和接续

(1)–(4) 用原格的同一份真空和正磁单位，未假定伸缩固定。(5) 针对题面 C 的同一无限体积自由态、全部正实格距、依格距确定的正单位、全部实 Schwartz 混合矩及任意其它确定正单位的非零弱子列只差正常数，沿用内外稿与盘缘稿的全格距换元、排慢漂移等条件链。没有推出纯幂或另找不同见证，也没有从 (1) 的收缩证明 (5) 所需常数。仅用收缩给 $\theta_{R,k}\le q^{-1}$，这个常数在固定切线上也有余量。

接续可检 (9) 中固定倍率的恢复误差，或比较同一个内侧有号算子 $A_*=\rho_R^{-1/2}g_R S_R\rho_R^{-1/2}$ 的两次反射。其在半径 $R$ 的对称二次范数平方为 $\Xi_R$，在半径 $kR$ 的为 $q^2\Xi_R\theta_{R,k}^2$。(2) 的长环带读数本来就有秩一首项。需要证明固定一步恢复后接近外径的远荷，或证明 (5) 的范数比较。两项均未得。
