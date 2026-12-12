# 光线软极限给标量多项式

采用[主端有理接触 (1)–(4)](../global/contact.md)、[02 零质量波 (1)–(5)](../../20261211-ising-c4-02-entropy/contact.md)及其上游约定。以下先取伸缩不变**概率**，只用质量 $M>0$ 紧带上的输出。$\ell,t,w$ 的范数平方常数为 $A,D,D$，$D>0$。本文是条件推导，所需因果分裂、软界及大动量估计分别见[分裂](split.md)、[双槽相容性](double.md)、[软极限](soft.md)、[大动量](hard.md)。还须核对所有上游假设。

## 记号和输入

取 $n,\bar n$ 为两条未来零向量，$n\cdot\bar n=1$，横向单位 $e^2=-1$，写
$$
 k=a n+q e,\quad l=b\bar n+r e,\quad
 p=k+l,\quad p^2=M^2,\quad v=q+r,\quad z=iM,\quad 2ab=M^2+v^2 .
$$
$k,l$ 是两应力槽的动量，极化为 $nn,\bar n\bar n$。在两个虚度为正时，把共同因果边值除以主端式 (2) 中同一个非零系数，所得振幅记 $U_+,U_\ell$。用 $[\,\cdot\,]_+=J_t^*+iJ_w^*$、$[\,\cdot\,]_\ell=J_\ell^*$。两侧色散关系对各标签有同一归一，先不计算该公共常数。

设
$$
 S_j(q,r)=r^2[\nu(q)Z_r]_j,\quad J(r)=D r^3/(r+z).
$$
由[主端式 (3)](../global/contact.md#余项只剩两个极点)及[02 式 (4)](../../20261211-ising-c4-02-entropy/contact.md#不含多项式歧义的交换式)，
$$
 U_+=S_++J(r)+P(q,r),\qquad
 U_\ell=S_\ell+P_\ell(q,r).                                        \tag{1}
$$
其中 $P$ 最初仅对 $r$ 为多项式。$P_\ell$ 是对称联合多项式，因为 $S_\ell$ 与实际标量振幅分别对称，且这两者之差对 $r$ 是有限次多项式。次数在正质量紧带一致。标量色散移项还用 $J_\ell^*v_r=0$。

另用两项物理输入。

* **软界与 Ward。** 令 $s=n/a-q e/a^2$。按约定 $k\odot s=(ks+sk)/2$。由 $nn=k\odot s+q^2ee/a^2$，在 $q\to0$ 而 $r$ 离零时，存在与标签无关的因子 $c_*$ 使
$$
 U_j=c_* B_j+o(q),\qquad
 B_j=\left[(s\cdot l) T_{\bar n\bar n}
                  +2(s\cdot\bar n)T_{k\bar n}\right]_j .           \tag{2}
$$
    方括号中是输出动量 $p$ 上的一枚真空应力波。极限以 $M,r$ 紧带测试。$a,b$ 可用推进选在紧带。
* **硬界。** 在 $q=Qx,r=v-Qx$，$Q\to\infty$，$x$ 在 $(1,2)$，$v$ 在充分小的开区间时，$U_j=o(Q^2)$，按 $M,x,v$ 的测试理解。

## 计算两个软表达式

按[08 静止标架](../../20261211-ising-c4-08-even-spectrum/average.md#固定质量上的两个正交分量)，令 $p$ 静止，$n$ 的空间部分沿第一轴。$n$ 的空间复坐标为 $b/M$，$e$ 的为 $-v/M+i$，$\bar n$ 的为 $(a/M)(v-z)/(v+z)$。这是由 $e\cdot p=-v$、$n\cdot e=0$、$\bar n\cdot e=0$ 及三者的范数直接确定的。对 $T_{XY}$，自旋行读 $D M^2$ 乘两空间复坐标之积，标量行读 $A[(p\cdot X)(p\cdot Y)-M^2 X\cdot Y]/2$。于是
$$
 \begin{aligned}
 B_+&=D\left[
 \left(\frac{v^2-z^2}{2}+qr\right)\frac{(v-z)^2}{(v+z)^2}
       +(v-z)^2-2q\frac{(v-z)^2}{v+z}\right],\\
 B_\ell&=\frac{A}{4}(-M^2+3r^2+4qr-q^2).                           \tag{3}
 \end{aligned}
$$
两式中 $s\cdot l=b/a+qr/a^2$。注意自旋行读 $T_{n\bar n}$ 的值为 $D(v-z)^2/2$，不能只取实部。

## 定出同一归一与第二个极点

[主端接触稿](../global/contact.md)给 $C(r)=-D r/(r+z)-u r/(r-z)$。将其代入该稿 (3)，一组特解为
$$
 \begin{aligned}
 P_0(q,r)=\frac{1}{4(q+z)}\big[
     &D(4q^3+7q^2r-3q^2z+2qrz-4qz^2-5rz^2+3z^3)\\
     &+u(q^2r+q^2z-2qz^2-rz^2+z^3)\big].
 \end{aligned}                                                     \tag{4}
$$
第二侧用 $P_0(-r,-q)$。直接代回即可核验。齐次解满足 $(v+z)^2P_{\rm hom}=(v-z)^2\widetilde P_{\rm hom}$，共同值为联合多项式，分别被 $(v+z)^2,(v-z)^2$ 整除。两因子在 $M>0$ 互素，故 $P=P_0+(v-z)^2 K$，$K$ 为联合多项式。此论证也可在每个紧带上逐系数作有限插值。

对固定非零 $r$，$S_j=O(q^2)$ 由[02 式 (2)](../../20261211-ising-c4-02-entropy/contact.md#零质量边界值)得。将 (1) 与 (2) 的常数项相比，得到
$$
      K(0,r)=
       \frac{c_* B_+(0,r)-J(r)-P_0(0,r)}{(r-z)^2}.                  \tag{5}
$$
右侧必须是 $r$ 的多项式。比较 $r=-z$ 的留数，$B_+$ 给 $-4Dz^3$，$J$ 给 $-Dz^3$，故 $c_*=1/4$。此时 (5) 化为
$$
                  K(0,r)=-5D/8+\frac{u z}{4(r-z)}.
$$
所以 $u=0$。以上只对有理式使用极点，实轴非空开区间的等式已经足够，未对真实振幅作跨割的复延拓。

## 标量一致性条件

由 (1)–(3) 得
$$
        P_\ell=\frac{A}{16}[3(q^2+r^2)+4qr-M^2]+q^2r^2 K_\ell,
$$
其中 $K_\ell$ 对称且为联合多项式。大动量剖面上，$\|S_\ell\|_{L^2(dM)}\le C Q^{5/2}$。若 $K_\ell$ 非零，则按 $q,v$ 展开，至少有 $Q^4$ 量级，与硬界冲突。故有候选精确式
$$
 \boxed{\quad
 U_\ell(q,r)=r^2[\nu(q)Z_r]_\ell
             +\frac{A}{16}[3(q^2+r^2)+4qr-M^2].
       \quad}                                                       \tag{6}
$$
由 $\|\partial_r v_r\|\lesssim |r|^{-1/2}$，在 $r=v-q$ 将 $Z_r$ 换成 $Z_{-q}$ 的输出误差为 $O(Q^{-1/2})$。$\|\nu(q)Z_r\|\lesssim\sqrt Q$，故 $r^2/q^2$ 也可换成一。再用硬界得到
$$
            [\nu(Qx)Z_{-Qx}]_\ell
                         \longrightarrow -A/8.                     \tag{7}
$$
此处只声称对正紧带 $M$、$1<x<2$ 的分布收敛。(7) 限制了 [08 的代数例子](../../20261211-ising-c4-08-even-spectrum/helicity/example.md)，见[检验稿](comparison.md)。一般情形下仍须从 (7) 推出 $A=0$ 或取得独立排除。
