# 伸缩积分式与不对易的实例

ising-02，Lacia。研究目标是[完整 Comparator C](../../../../../../Lean/constructive-qft-comparator/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。本页限于**抽象内部表示**，沿用 08 在 `995b683e` 的[全速度例](../../20261211-ising-c4-08-even-spectrum/helicity/exact.md)与[调权例](../../20261211-ising-c4-08-even-spectrum/helicity/domain.md)，不另造模型。取调权参数 $l=5$。将该例写回真长度，直接得到[伸缩积分式 (1)–(4)](../balance/virial.md)的全部标量等式与局部方程，且
$$
 \boxed{\quad Cd=0,\qquad B>0,\qquad
          J_0=\tfrac98 B,\qquad
          \|\mathcal R v\|^2=\tfrac72 B,\qquad
          \|\mathsf M\mathcal R v\|^2=\tfrac92 B .\quad}             \tag{1}
$$
尤其即使一并保留 $\|\mathsf M\mathcal R v\|^2=4\|\mathsf M N\|^2$，从径向铅笔正性及这些总量仍不能得 $J_0<B$。该例不满足[完整向量式 (3)](../balance/vector.md)，也不是 Ising 切线。08 已在上述调权稿用质量带排除它。此处核查新积分式能否单独排除，未复证其三个应力标签上的压缩色散。

## 真长度上的联络

以 $r$ 表原例的辅助长度，$\lambda=\sqrt\kappa$ 表真长度。只有最后两份缩放块上 $\lambda=a r$，其中 $a=\sin\zeta,\ b=\cos\zeta,\ 0<\zeta<\pi/2$，角概率为 $w\,d\zeta=(l-1)a^{l-2}b\,d\zeta$。其余块一律 $\lambda=r$，无联络。原闭型见[连续例 (2)](../../20261211-ising-c4-08-even-spectrum/helicity/continuous.md)，在缩放块把原波写成
$$
          f(r,\zeta)=a^{1/2}F(ar,\zeta),\qquad
          F(\lambda,\zeta)=\lambda^{1/2}\psi(\log\lambda,\zeta).
$$
第一个换元是 $dr$ 到 $d\lambda$ 的酉，第二个换元采用[真长度型 (1)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md)的能量规范。以 $x=\log\lambda$，则原质量平方的型为
$$
    \int \left( a^2|(\partial_x+1/2)\psi|^2+
              |a\partial_\zeta\psi+b(\partial_x+1)\psi|^2\right)
                                                  dx\,w\,d\zeta .
$$
直接使用 $\partial_\zeta(ar)=rb$ 即得。故在角内带光滑紧支测试上，记 $L=a\partial_\zeta+b$，有
$$
 \begin{aligned}
      A&=a^2/4+L^*L,\\
      T=iC&=\tfrac12(bL-L^* b)
           =ab\,\partial_\zeta+\tfrac12((l-1)b^2-2a^2).
 \end{aligned}                                                       \tag{2}
$$
这个铅笔对每个实频率非负，$C$ 从 $A$ 的型域有界到角空间，因为 $T-bL$ 是有界乘子。在角内带用紧支光滑函数算 $[A,T]$，二阶项系数 $-2a^2(ab)'+ab(a^2)'=2a^4$，所以角算子不强对易。泄漏向量 $d$ 只在未缩放块中，满足 $Ad=9d/4$、$Cd=0$。

## 各项范数

令 $\sigma=\sqrt{\pi/2}$，$D_*=3701$。用 $d,v_*,w_*$ 表[原例 (3)–(4)](../../20261211-ising-c4-08-even-spectrum/helicity/example.md)的角向量，避免与伸缩积分式的 $v$ 混淆。记 $u=v_*+iw_*$。在原 $dr$ 表示，
$$
       z=\sigma e^{-r}((1+r^{-1})d+u),\qquad
       v=\sigma d/r-z,\qquad D=r\partial_r .
$$
对于 $d$ 列用三半阶型，对于 $u$ 用常数角向量的半轴拉普拉斯型，故在开半轴上 $\mathsf M^2 z=-z,\ \mathsf M^2 v=z$，这就给[伸缩积分式 (4)](../balance/virial.md)。由调权稿 $B=\sigma^2$、$\|N\|^2/B=7/8$。在未缩放块也置 $a=1,b=0$。由每一缩放块的常数角向量平方范数为 $l+1$ 及 $\mathbb E a^k=(l-1)/(l-1+k)$，
$$
 \|u\|^2=2D_*-1,\quad
 \|a u\|^2=2D_*-5,\quad
 \|a^2u\|^2=2D_*-1-\frac{8(l+1)}{l+3}.
$$
$d$ 与这三份向量均正交，因 $d$ 无缩放块分量。用 $\int r^k e^{-2r}dr=k!/2^{k+1}$ 得
$$
 \begin{aligned}
 A_0/B&=5/4+\|a u\|^2/4=D_*/2,\\
 P/B&=3/4+\|a u\|^2/4=D_*/2-1/2,\\
 Y_2/B&=7/4+3\|a^2u\|^2/4=3D_*/2-7/2 \qquad(l=5).
 \end{aligned}
$$
因此 $5A_0/4-P/2-Y_2/4=9B/8=2B-\|N\|^2$。由局部方程的两权分部积分，$H_0(v)/B=3,\ W_0(v)/B=1/2,\ H_2(z)/B=19/4,\ W_2(z)/B=3/8$。本例所需图可积性也可在缩放块从 (2) 直接读出。$v$ 对应的 $F$ 含因子 $a^{-1/2}e^{-\lambda/a}$，其对数长度导数、$a\partial_\zeta$ 导数只添 $r$ 的多项式和有界角因子。乘 $\lambda z$ 所需的一次长度同理。

最后直接用 $\mathcal R v=\lambda^2 z+D(D-1)v$。$d$ 列给 $2v_d$，范数平方和质量型值各为 $2B$，因为 $v_d/\sigma$ 对应归一三半阶变换下的 $(1+M^2)^{-1}/\sigma$。未缩放的其余部分给零。两份缩放块给 $b^2r^2v$，故
$$
 \begin{aligned}
   \Re\langle v,\mathcal Rv\rangle/B
      &=1+\tfrac12(l+1)\mathbb E b^2=2,\\
   \|\mathcal Rv\|^2/B&=2+\tfrac32(l+1)\mathbb E b^4
                                      =2+\frac{12}{l+3},\\
   \|(1+\mathsf M^2)^{1/2}\mathcal Rv\|^2/B
      &=4+2(l+1)\mathbb E(b^4+a^2b^2)=8 .
 \end{aligned}
$$
末行用 $r^2 e^{-r}$ 的平方范数 $3/4$、其导数的平方范数 $1/4$，以及 $|\partial_\zeta b^2|^2=4a^2 b^2$。取 $l=5$ 即证 (1)。相应 $\|\mathsf M N\|^2=2B-\|N\|^2$ 由[调和能量极化 (1)](../../20261211-ising-c4-07-radial-comparison/wave/gram.md)给出，在本例也可直接对 $Z=\sigma d/r$ 用全剖面速度及开轴上的 $\mathsf M^2 Z=0$，先取双端长度截断再令截断移开。两端误差由 $|1-\widehat\mu(1)|\le\min(2,r^2/2)$ 在 $d$ 块上的估计消失。

作为交叉检验，(2) 在缩放块的 $F$ 上直接给 $T F=((r+l/2)b^2-1)F$。积分得 $\|Tv\|^2/B=(l^2+1)/(l+3)=13/4$。联络与角能量的交叉项不能依强对易时的做法丢掉。
