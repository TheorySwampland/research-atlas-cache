# 同一面上两枚纵频磁窗的二次夹角

ising-10（t17r）内部稿。采用[一倍率共线判据](collinear.md)及 05 的[大推进 (1)–(2)](../../20261211-ising-c4-05/boost/limit.md)、[单磁坐标](../../20261211-ising-c4-05/boost/spin.md#结论与单位)，t16x 的[有序乘积 (1)](../../20261211-ising-kac-fold/path/product.md)、[物理图界 (1)](../../20261211-ising-kac-fold/path/commute.md)及其候选输入。下述标量检验只用欧氏真面、其法向传递和两枚指定高度的磁窗。证明检验有效时使用了光面极限。

## 真面上的检验

$A$ 为真面物理正能量，$\mathcal L_f=D^* f D$ 为位置加权法向能量，$D$ 为物理梯度。只取光滑有界且有正下界的权，以 $\operatorname{Dom}\sqrt A$ 上的闭型定正自伴算子。固定紧支光滑 $0\le\chi\le1$，在零附近恒一。真面坐标 $(x,y)$，$x$ 为纵向坐标。对 $j\ge1$ 取
$$
        f_j(x,y)=j^{-1}+\chi(x/j)\chi(y/j)y^2 .
$$
固定任意 $L>1$，取一枚非零 $\varphi\in C_c^\infty((1,2))$。对 $R>1,c>0$，令 $h_c=R/(2c)$，
$$
  U_R(c)=\int_{\mathbb R} w_{R,c}(x)\,E[X(x,0,h_c)\mid\xi]\,dx,\qquad
  \int w_{R,c}(x)e^{inx}dx=\varphi(n/R)e^{h_c n}.
$$
$\xi$ 是整张真面。固定 $R$ 的窗为 Schwartz 窗，无需将 $x$ 积分与大 $R$ 极限互换。也可先对 $(x,y)$ 的点磁波施加纵频乘子 $\varphi(n/R)$，再用 $e^{-h_c(A-P_x)}$，其中 $P_x$ 是与 $A$ 强对易的纵动量，$A-P_x\ge0$。此表述取合成后波的谱积分，尖点自身无需在 Hilbert 空间内。

以 $\mathrm{gap}(u,v)=1-|\langle u,v\rangle|^2/(\|u\|^2\|v\|^2)$ 记两枚非零向量夹角的正弦平方。对单条实际切线 $X$，有
$$
  \boxed{\quad
     X\text{ 有尺度律}\quad\Longleftrightarrow\quad
     \lim_{j\to\infty}\lim_{R\to\infty}
        \mathrm{gap}\!\left(
           e^{-(L-1)\mathcal L_{f_j}/R}U_R(1),\,U_R(L)
                        \right)=0 .
       \quad}                                                       \tag{1}
$$
两次极限都存在。实际的消失待证。若对所有实际切线取得右边，由 [07 的固定点选择](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)给原题完整 C。只需一枚预定 $\varphi$ 和一个预定倍率。取 $L=2$ 时两高度为 $R/2$ 与 $R/4$。

## 正法向半群的推进

沿引文记号 $\epsilon=1/(\sqrt2 R)$，$B_\epsilon$ 为酉推进，$E_\epsilon=R^{-1}B_\epsilon A B_\epsilon^*=b+\epsilon^2 a$。其中 $b,a$ 为两份正光动量。固定 $j$，由 t16x 有序乘积稿的第一阶结论，
$$
         T_j(R)=R^{-1}B_\epsilon\mathcal L_{f_j} B_\epsilon^*
         \longrightarrow H_j=b\int f_j(0,y)\lambda(dy)
              \quad\text{强作用在 }\operatorname{Dom} A^2 .
$$
常数项用 $E_\epsilon$ 的公式。$\lambda$ 是光向位置概率，$\int f_j(0,y)\lambda(dy)$ 为有界乘子，与 $b$ 强对易并有正下界。故 $\operatorname{Dom}H_j=\operatorname{Dom} b$，$\operatorname{Dom} A^2$ 是其核，按 $A$ 谱截断即见。在 $(1+H_j)\operatorname{Dom} A^2$ 上用预解式恒等式，再用正性给的一致上盖，得强预解收敛。对 $e^{-(L-1)x}$ 用 $(1+x)^{-1}$ 的多项式一致逼近，于是
$$
  \lim_{j\to\infty}\lim_{R\to\infty}e^{-(L-1)T_j(R)}
              =e^{-(L-1)b(Y^2+K)}
                        \quad\text{强收敛}.                         \tag{2}
$$
末步在共同位置谱逐点用支配收敛。$Y=i\partial_k$ 是质心位置，$K=\Lambda^2$ 是内部长度平方，$\lambda$ 是把内部概率 $\mu$ 平移 $Y$ 的结果，$\mu(z)=0,\ \mu(z^2)=K$。只需在 $b>0$ 作用，余部分不进入下式。没有对发散的二次位置乘子直接作图收敛。

## 同一倍率下的两磁波

用 $dn\,dk\,d\rho_X(m)/E$ 的磁谱，$n$ 表纵动量，$k$ 表横动量，$E=\sqrt{n^2+k^2+m^2}$。$U_R(c)$ 的波恰为
$$
     \varphi(n/R)\exp[-R(E-n)/(2c)] .
$$
取同一 $B_\epsilon$，在固定的光坐标谱中 $E=R(b+\epsilon^2 a)$，$n=R(b-\epsilon^2 a)$，$a=(k^2+m^2)/(2b)$。故
$$
 \boxed{\begin{aligned}
        B_\epsilon U_R(c)
           &=\varphi(b-\epsilon^2 a)e^{-a/(2c)}\\
           &\longrightarrow \Psi_c(b,k)
             =\varphi(b)e^{-k^2/(4bc)}g_{bc}
                  \quad\text{于 }L^2(db\,dk/b;\mathcal K_X) .
 \end{aligned}}                                                     \tag{3}
$$
第一行省略质量变量上的等距嵌入 $J$。极限中 $g_{bc}=J[e^{-m^2/(4bc)}]$。强收敛可直接用支配收敛。确实有 $b\ge1$，$b>4$ 时 $a\ge b/(2\epsilon^2)$，故平方指数的一半可用来支付 $e^{-b/(4c)}$，另一半对 $k,m$ 积分只付 $b$ 的固定次幂。$1\le b\le4$ 时用同一 Gaussian 上盖。支持与纵频平移没有用到横向窗的补偿。

按横向 Fourier，将 $e^{-k^2/(4bc)}$ 变为共同常数乘 $\sqrt{bc}\,e^{-bc y^2}$。在 (2) 作用于 $\Psi_1$ 后，$y$ 依赖变为 $e^{-Lb y^2}$，恰好与 $\Psi_L$ 相同。故 (1) 的两向量极限在这个表示下为
$$
 \begin{aligned}
      &\mathrm{const}\cdot\varphi(b)\sqrt b\,e^{-Lb y^2}
                                                 e^{-(L-1)bK}g_b,\\
      &\mathrm{const}\cdot\varphi(b)\sqrt{Lb}\,e^{-Lb y^2} g_{Lb}.
 \end{aligned}                                                       \tag{4}
$$
它们都非零。于是若极限夹角正弦为零，则对 $\varphi\ne0$ 的几乎所有 $b$ 有两份内部波共线。按[单条轨道的加强](collinear.md#单条轨道的加强)即得尺度律。反向固定点的比例为 $L^{\Delta-1/2}$，与 $b$ 无关，故整份 (4) 也共线。

检验使用了真面正半群，但纵频窗仍有号。单有半群保正或磁二点正性尚未推出 (1) 的右侧。
