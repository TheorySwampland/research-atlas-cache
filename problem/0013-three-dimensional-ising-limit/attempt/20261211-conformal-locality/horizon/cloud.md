# 固定负转移的整面平方和仍允许增宽缝内的相位

沿用 t16v [低能相位积 (1)–(4)][phase]的单枚实际切线和候选输入，特别是有界真面型域局部变量与严格体臂。另用 [Buchholz 型整面估计 (7)–(8)](radial.md#二维网格)和真面局域网。这里改变相位方片的位置，并直接检验所有严格锥外转移。下例不是不等虚度的磁纪录波，缺少它的协变结构、共同点型及楔交换。

## 结论

固定 $0<a<1$ 和 $M>1$。取 $N_n\to\infty$ 充分稀疏，置 $q_n=e^{N_n}$，$Y_n=N_n^M$，并写
$$
        G_n=\{|x|<Y_n N_n^{-a},\quad Y_n<y<2Y_n\},\qquad
        S_{w,l}=\{|x|<w,\quad |y|>l\}.
$$
对面片 $G$，$D_G$ 是一减给定 $G$ 外全部记录的正交投影。普通能量为 $D$。存在弱零向量列 $z_n$，$\|e^D z_n\|\le1$，满足
$$
    \boxed{\quad
       \lim_{l\to\infty}\limsup_n\|D_{S_{w,l}}z_n\|=0
                  \quad(w>0\ \text{固定}),\qquad
       \liminf_n\|D_{G_n} z_n\|>0 .
      \quad}                                                        \tag{1}
$$
特别 $\|z_n\|$ 不趋零。对任意 $\widehat k\in C_c^\infty(V_+^c)$，取局域元 $C$ 在固定菱形的有界单位球内，仍记 $T_k(C)=\int k(b)\tau_b(C)\,db$。每单位方格内至多 $K$ 枚的零时中心 $X_i$ 有
$$
     \boxed{\qquad
         \lim_{R\to\infty}\limsup_n
          \sum_{i:\,|X_i|>R}\|\tau_{X_i}(T_k(C))z_n\|^2=0 .
            \qquad}                                                 \tag{2}
$$
对中心表及 $C$ 一致，也可在每个中心各选一个 $C$。对固定半宽方片 $U$，(2) 同样适用于 $C=D_U$。此外，任意固定有界局域元 $B$ 都满足
$$
             \lim_{T\to\infty}\limsup_n\|e^{-TD}B z_n\|=0 .          \tag{3}
$$
所以即使另加固定局域操作后的零能排除及全部固定能量图，(2) 和定宽删缝也不能单独推出变宽删缝或强预紧。这里允许 $M$ 固定任意大，仍只占一个多对数远段。

## 稀疏相位

设 $L_n=\lambda Y_n N_n^{-a}$，$\lambda>0$ 稍后固定得充分小。取半宽 $L_n$、中心 $(3L_n,3Y_n/2)$ 的方片 $B_n$。按[相位积 (2)][phase]中的小盒构造和平移，存在只读 $B_n$ 的实函数 $a_n$，梯度位置支撑在同一片内，满足
$$
        |a_n|\le1,\quad\operatorname{Var}(a_n)\ge c_0,\qquad
        \|\sqrt D a_n\|^2\le C/L_n .
$$
令 $F_n=e^{ia_n}$，则 $|\mathbb E F_n|\le\rho<1$。取 $N_1$ 充分大和 $N_{n+1}\ge N_n^{K_0}$，$K_0$ 固定充分大，使各片远隔且 $L_{n+1}\ge L_n^2$。置
$$
       Z_n=\prod_{j=1}^n F_j,\quad
       W_{m,n}=\prod_{j=m+1}^n F_j,\qquad z_n=e^{-D}Z_n .
$$
因各梯度支撑不相交，$|F_j|=1$，有
$$
       \|\sqrt D Z_n\|^2\le C/L_1,\qquad
            \|\sqrt D W_{m,n}\|^2\le C/L_{m+1}\quad(n>m).
                                                                    \tag{4}
$$
$Z_n$ 弱趋零及 (3) 的论证同[相位积 (4)][phase]。具体地，固定 $m$ 充分大时 $B Z_n=(B Z_m)W_{m,n}$，前项可由固定有界紧支面柱在二次空间中逼近。取其中第 $j$ 至 $l$ 个远因子，在高度 $2T$ 的另一面及其余零时读数之前，将该段与两端分开，再逐段分开各相位。对 $n>l,\ T\ge Y_{l+1}$，谱配对 $\langle BZ_n,e^{-2TD}BZ_n\rangle$ 在柱逼近后上盖为
$$
           C_{\rm 柱}
              \left(\rho^{l-j+1}+
                     \sum_{i=j-1}^{l}(Y_i/Y_{i+1})^\alpha\right)
$$
另加柱误差，$\alpha$ 为体臂幂。这里相位支撑仍落在以原点为心、半径与 $Y_i$ 可比的方环，只需在混合估计中用 $Y_i$ 代原来的层半径。先定大 $j$ 再增大 $l$ 即证。普通柱配对无需另一面。用
$$
                 e^{-D}=\int_{\mathbb R}\frac{e^{itD}}{\pi(1+t^2)}dt
$$
及局域网的实时间平移，把 $B$ 对各固定 $t$ 换成 $e^{-itD}B e^{itD}$ 得 (3)，支配上盖为 $\|B\|$。

## 两种宽度

取 $n>m$，由 (4) 对每个固定 $t$ 有
$$
                \|(e^{itD}-1)W_{m,n}\|
                                  \le C\sqrt{|t|/L_{m+1}} .
$$
将 $e^{itD}Z_n$ 写成实时间平移后的乘法 $M_{Z_m}$ 作用在 $e^{itD}W_{m,n}$ 上，后者换回 $W_{m,n}$ 后，前者在 $|t|\le cY_{m+1}$ 与尾因子乘法精确对易，$c$ 固定充分小。因此按上面的 Cauchy 核积分，
$$
       \sup_{n>m}\|z_n-W_{m,n}e^{-D}Z_m\|
                       \le C(L_{m+1}^{-1/2}+Y_{m+1}^{-1}).          \tag{5}
$$
对固定 $w$，$m$ 大时尾乘法只读 $S_{w,l}$ 以外，因 $x>2L_j$ 于 $B_j$。所以它与 $D_{S_{w,l}}$ 对易。对每个固定的 $e^{-D}Z_m$，以有界紧支面柱逼近可令 $l\to\infty$ 时损失趋零。最后送 $m\to\infty$，得 (1) 首式。

$B_n$ 到 $G_n^c$ 的距离至少是 $cY_n N_n^{-a}$。由[整组远端的条件密度][mix]，取 $\lambda$ 充分小可使
$$
             \big|\mathbb E[F_n\mid G_n^c]\big|
                            \le\rho+C\lambda^\alpha\le(1+\rho)/2 .
$$
较早的相位都只读 $G_n^c$，故 $\|D_{G_n}Z_n\|^2\ge1-(1+\rho)^2/4$。又由 (4) 有 $\|z_n-Z_n\|\le C/\sqrt{L_1}$，固定 $\lambda$ 后增大 $N_1$，得 (1) 次式。

## 所有固定严格负转移

把 $\operatorname{supp}\widehat k$ 以有限枚光滑窗分开，每份在某一固定未来单位类时方向 $v$ 上至少下降 $\delta>0$。记 $B_i=\tau_{X_i}(T_k(C_i))$ 为其中一份。它消去 $P\cdot v<\delta$ 的输入，故由[整面递推](radial.md#二维网格)
$$
        \sum_i \|B_i w\|^2
           \le C_{k,K}\|(1+D)^{1/2}\mathbf1_{\{P\cdot v\ge\delta\}}w\|^2
           \le C'_{k,K}\|\sqrt D w\|^2 .                            \tag{6}
$$
此处 $P$ 为时空总动量。近处交换子行和只用单位球，远处由共同支撑及 $k$ 的快降，允许各 $C_i$ 不同。对 $n>m$ 以 $w=W_{m,n}$ 使用 (6)。对固定 $m$，乘法 $M_{Z_m}$ 是紧支有界局域元，故
$$
       \|[B_i,M_{Z_m}]\|\le C_{m,k,j}(1+|X_i|)^{-j}
$$
对任意固定 $j$，只须把 $k$ 截至距中心小固定比例内。于是
$$
       \lim_{R\to\infty}\limsup_n
            \left(\sum_{|X_i|>R}\|B_i Z_n\|^2\right)^{1/2}
                         \le C_{k,K}/\sqrt{L_{m+1}} .
$$
送 $m\to\infty$。对 $e^{itD} Z_n$ 将 $C_i$ 共同平移回去，仍是各固定 $t$ 下的有界支撑。按 (6) 和 (4) 外层有一致上盖，与 $t$ 无关，故以 Cauchy 核积分的 Minkowski 不等式及支配收敛得到 (2)。$D_U$ 用[逐档逼近 (8)](radial.md#真实方片的负转移)即可。

这一构造在固定切线的真面上完成，不问 $q_n$ 是否是任何纪录。式 (2) 的严格间隙和测试尺度均预先固定。它没有核实随中心半径缩窄的能量转移，亦不声称 (2) 有[磁指数酉的逐点速率 (2)](radial.md)。

[phase]: ../../20261211-tangent-uniqueness/shell/ground/infrared.md
[mix]: ../../20261211-tangent-uniqueness/fk/mixing.md
