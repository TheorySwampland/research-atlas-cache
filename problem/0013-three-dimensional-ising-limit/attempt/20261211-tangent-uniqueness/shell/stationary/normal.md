# 首态平均的法向二阶上盖和任意 Lipschitz 速度

沿用[联合型余项 (1)–(8)](hodge.md)、[混合分割 (1)–(5)](pair.md)、[短时磁模 (1)](loss.md)、[跳率 (2)][rate]及[位置乘法 (3)][axis]的记号与候选输入。仍写 $U_f=Z_r(f)$，$|f|\le1$ 支在单位方片，$g$ 是磁二点的平方根，$0<r\le1$。$A=D^*D$，$\delta=D^*$，$\mathfrak h$ 是标记型。以下对实际切线一致。

## 结论

有不含任意小幂损失的上盖
$$
                    \boxed{\quad \|A U_f\|_2\le C g(r).\quad}       \tag{1}
$$
所以
$$
   \left\|\frac{1}{r a_r(1)}\int f(x)L_{|y-x|^2}v_{r,x}\,d^2x
                                  -\lambda_r U_f\right\|_2
                               \le C r g(r) .                         \tag{2}
$$
$L_{|y-x|^2}v_{r,x}$ 按 $L_{\rho_x}v_{r,x}-r^2 A v_{r,x}$ 使用。右边趋零，因为 $\beta<1$。

对任意实 Lipschitz 位置函数 $\varphi$，斜率至多一，无上确界要求，置
$$
       T_{\varphi,f}(y)=\varphi(y)D_y U_f-D_y U_{\varphi f}.
$$
则任取 $0<\sigma<2-2\beta$，
$$
  \boxed{\quad \mathfrak h(T_{\varphi,f})\le C_\sigma r^\sigma ,
       \qquad
       \|\delta(\varphi D U_f)-A U_{\varphi f}\|_2
                                  \le C_\sigma r^{\sigma/2}.\quad}    \tag{3}
$$
例如在 $f$ 支撑上为零的任意此种速度，作用于首态平均的结果都小。第二项在本文仅用梯度伴随表示，不需要约定有号速度的一般自伴扩张。对固定紧支面窗，各式常数可按有限片分解改变。

## 一次位置乘法的平方和

设 $\sum_j\chi_j^2=1$ 为任意固定有限组 Lipschitz 位置分割，满足
$$
            \sum_j|\chi_j(y)-\chi_j(z)|^2\le C_0\min(1,d^2/l^2),
                     \qquad d=|y-z|.
$$
对每个 $V\in\mathscr V$，
$$
 \begin{aligned}
       \sum_j\mathfrak h(\chi_j V)&\le C\left(\mathfrak h(V)+l^{-1}\|V\|^2\right),\\
       \mathfrak h(V)&\le C\left(\sum_j\mathfrak h(\chi_j V)+l^{-1}\|V\|^2\right).
 \end{aligned}                                                       \tag{4}
$$
常数只依赖模型和 $C_0$。确实两型之差的绝对值至多
$C_0 E\iint k\min(1,d^2/l^2)|V_y V_z| M_y M_z$。按[跳率 (2) 的全部距离证明][rate]及[位置乘法 (3)][axis]，这项至多
$$
       C_\eta \left[l^{-\eta}\mathfrak h(V)^{1-\eta}\|V\|^{2\eta}
                                        +l^{-1}\|V\|^2\right],
                 \qquad 0<\eta<2(p-1).
$$
证明只用二次小距离、常数大距离这两条上盖。用 Young 付 $\mathfrak h(V)/2$ 及余量即得 (4)。

## 到各位置片的距离分类

取 $l$ 为满足 $r\le l<2r$ 的二幂，用[联合型余项的单位片细分](hodge.md#单位片的细分)中的位置分割，网格边长 $l$。选固定大常数 $K_0$，使其超过稍后要吸收的乘法常数。最外位置分量可改到半径 $2K_0$ 之外，$3K_0$ 以后恒一，(4) 的 $C_0$ 仍有绝对上盖。对每个有界支撑的 $\chi_j$ 选其支撑附近的网格中心 $z_j$。

对每个 $j$ 单独分解面权 $f$。从单位方片开始二幂细分，当前片 $Q$ 边长 $s\ge l$，中心 $o_Q$。若 $|z_j-o_Q|\ge K_0s$，则收下该片为远片，不再细分。否则若 $s>l$ 就细分四等份，若 $s=l$ 则收下为近片。对最外位置分量直接把整个单位方片记作远片。固定 $j$ 时，每档至多 $C_{K_0}$ 枚所收方片，因为除单位片外，父片中心的距离小于 $2 K_0 s$。若 $Q$ 对 $j$ 是远片，则 $|y-o_Q|\ge K_0 s/2$ 于 $\operatorname{supp}\chi_j$。

记 $I_Q$ 为把 $Q$ 收作远片的全部位置指标集合。对任意支于 $Q$ 且上确界至多一的 $u$，有
$$
                \sum_{j\in I_Q}\mathfrak h(\chi_j b_u)
                                      \le C s^2 g(s)^2.              \tag{5}
$$
这里 $b_u=D U_u$。先由[单磁窗 (1)](probe.md)和[联合型余项 (1)](hodge.md)的长度换元，
$$
   \|U_u\|_2\le C s^2 g(s),\qquad
   \mathfrak h(R_u)\le C s^4 g(s)^2,\qquad
   \|R_u\|^2\le C r s^4 g(s)^2 .
$$
末项也可直接由[互测 (5)](pair.md)，对 $|u|$ 用第一项即可。这里的 $R_u=[(y-x)b_x]_u$，不受方片中心平移影响。因此 (4) 给
$\sum_j\mathfrak h(\chi_j R_u)\le C s^4g(s)^2$。又由互测和远距离，
$$
       \sum_{j\in I_Q}\|\chi_j b_u\|^2\le C r s^2g(s)^2 .
$$
写 $q_i(x)=(x_i-(o_Q)_i)/s$，在 $Q$ 上 $|q_i|\le1$。置 $a(y)=(y-o_Q)/|y-o_Q|^2$，于距离小于 $K_0s/2$ 处平滑延拓，上确界 $C/(K_0s)$，斜率 $C/(K_0s)^2$。则
$$
          \chi_j b_u=a\cdot\chi_j R_u
                             +s\sum_i a_i\chi_j b_{q_i u}
                              \quad(j\in I_Q).
$$
将 (5) 左侧对该片允许的 $u$ 取上确界，记作 $B_Q$。由[位置乘法 (3)][axis]，
$$
   B_Q\le C s^2 g(s)^2 + C K_0^{-2} B_Q .
$$
细看余量，第一项的乘法另有 $C (K_0s)^{-3}\|R_u\|^2$，第二组另有 $C s^2 (K_0s)^{-3} r s^2 g(s)^2$，均可用 $r\le s$ 支付。$B_Q$ 对固定 $r$ 有限，取 $K_0$ 足够大即证 (5)。

若 $Q$ 被收作近片，$s=l$。对相应的全部 $j$ 也有 (5)。事实上在长度单位 $l$ 中半径 $r/l\in(1/2,1]$，可直接用[二次位置图估计 (1)][radial]和磁窗下盖，得到 $\|A U_u\|\le C l g(l)$、$\|b_u\|^2\le C l^3 g(l)^2$，缩放时 $A$ 带 $l^{-1}$，梯度平方也带 $l^{-1}$。故 (4) 足够。

## 法向上盖

按上一节对每个 $j$ 作的分解，在每个尺度 $s$ 只须对 $C_{K_0}$ 份输入取平方和。换次序再用 (5) 及同档总共不超过 $s^{-2}$ 枚方片，得到
$$
    \left(\sum_j\mathfrak h(\chi_j b_f)\right)^{1/2}
          \le C_{K_0}\sum_{s=l,2l,\dots,1}
                   \left(s^{-2}s^2g(s)^2\right)^{1/2}
          \le C g(r).
$$
最后按磁滑动幂从 $l$ 向一求和。用[短时磁模 (1)](loss.md)的 $\|b_f\|^2\le C r g(r)^2$，再用 (4) 第二式得
$\|A U_f\|^2=\mathfrak h(b_f)\le C g(r)^2$，即 (1)。(2) 随即由本征式得到。

## 任意斜率一的速度

对 $\varphi$ 减常数不改 $T_{\varphi,f}$，设 $\varphi(0)=0$。它属于 $\mathscr V$，因为 $(\varphi(y)-\varphi(x))/\sqrt{\rho_x(y)}$ 为上确界一、斜率 $O(1/r)$ 的乘子。先令
$$
              H_*(r)=H(r)+\sup_{\varphi,f,X}\mathfrak h(T_{\varphi,f}).
$$
该量在离零的紧段一致有界。对任意固定位置分割，[混合分割 (3)](pair.md)的误差上盖同样适用于 $T_{\varphi,f}$。确实仅用 $|\varphi(y)-\varphi(x)|\le |y-x|$ 和 $b_x\ge0$ 就保留了该稿 (5) 和带 $Y^q$ 的粗界。

逐项核对[联合型稿](hodge.md)在分片后所需的估计。

* 对远位置指标 $j\in I$，令 $\psi_j(y)=\chi_j(y)\varphi(y)/|y|^2$。因 $\varphi(0)=0$、斜率至多一，$\psi_j$ 在大圆外斜率逐环为 $O(|y|^{-2})$，满足该稿 (2) 的要求，误差常数对 $\varphi$ 一致。把 $T_{\varphi,f}$ 减去 $\varphi(y)W_f/|y|^2$ 后，只余 $-b_{\varphi f}$、$2\sum_i \varphi(y)y_i b_{x_i f}/|y|^2$ 和 $-\varphi(y)b_{q f}/|y|^2$。各系数在半径 $L/2$ 外上确界 $O(1)$、斜率 $O(1/L)$，可向内同阶延拓。用该稿 (3) 证明的 $B_I$ 上盖，得 (3) 对 $T_{\varphi,f}$ 成立。
* 反对称部分有
$$
    \mathrm d(\chi_j T_{\varphi,f})
        =(\chi_j(y)\varphi(y)-\chi_j(z)\varphi(z))c_f
                      -(\chi_j(y)-\chi_j(z))c_{\varphi f}.
$$
    因 $|\varphi(y)|\le |y|$，该稿 (5) 原样适用，只把最后的 $c_{x_i f}$ 换成 $c_{\varphi f}$。在单位方片上 $|\varphi|\le1$，故该稿 (4) 的上盖适用。
* 对边长 $l$、中心 $o_i$ 的片换元，速度换成 $(\varphi(o_i+l y)-\varphi(o_i))/l$，斜率仍至多一。余项与 $R$ 有相同的长度换元，近组直接用 $H_*$。因此该稿 (6)、(7) 和 (8) 全部适用于 $H_*$，常数只须增大固定倍。

照该稿末段迭代，得到 (3)。这里允许斜率一函数依赖 $r$，不对它的二阶导数作假设。

[rate]: ../../harnack/rotation/rate.md
[axis]: ../../harnack/rotation/axis.md
[radial]: ../../harnack/rotation/radial.md
