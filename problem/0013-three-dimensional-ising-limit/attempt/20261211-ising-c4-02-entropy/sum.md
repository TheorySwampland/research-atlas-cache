# 有理接触项的和式

ising-c4-02，Lacia。承接 [接触项 (1)–(5)](contact.md) 与 ising-c4-07 的 [逐侧有理式 (1)](../20261211-ising-c4-07-radial-comparison/global/contact.md)，均作候选输入。以下不需要 [调和能量](harmonic.md) 的额外假设。用 $\pi$ 表圆周率，$N=\nu(1)Z$，$Y=\kappa Z_1$，$B=\langle Z,N\rangle$。$Z$ 出现在左槽时读 [接触稿](contact.md) 的近似极限。$\Re$ 表实部，内积第二槽线性。

## 三个读数

令 $v'_r=\partial_r v_r$，$r\ne0$。$D$ 为 $t,w$ 标签的质量谱常数，$u$ 为 07 的第二个实系数，即
$$
         C(r)=-D\frac{r}{r+iM}-u\frac{r}{r-iM}.
$$
则
$$
 \boxed{\begin{gathered}
    \|\Lambda Z_1\|^2=\pi D/4,\qquad
    \Re\langle Z_1,N\rangle=-\pi u/8,\qquad
    \Re\langle v'_1,N\rangle=-\pi u/16,\\
    \langle Z,Y\rangle=2B .
 \end{gathered}}                                                     \tag{1}
$$
其中 $\Lambda=\sqrt\kappa$。归一 $\|\Lambda Z_1\|^2$ 对第二个系数无依赖。

更一般地，设 $q r s\ne0$，$s=q+r$，记
$$
        I_s(a)=\frac{\pi |a|}{(|s|+|a|)^2}\mathbf1_{\{as<0\}}.
$$
则
$$
 \boxed{\quad
    4s\,\Re\langle v'_s,\nu(r)Z_q\rangle
         =r^2\big[D(I_s(-q)-I_s(r))+u(I_s(q)-I_s(-r))\big] .
 \quad}                                                              \tag{2}
$$

## 证明

为便于取实部，取内部实结构，使 $J_t,J_\ell$ 对实输入为实，$J_w$ 对实输入为纯虚。横向反射使 $t,\ell$ 偶，$w$ 奇，并把 $\nu(q)$ 换为 $\nu(-q)$。故 $N,Y$ 和 $\nu(q)Z_r$ 均被两反射的复合保持。对这些向量的 $J_t^*,J_w^*,J_\ell^*$ 读数都为实。下文所有带不衰减 $t1$ 的等式先乘 [接触稿](contact.md) 的 $H_0(\epsilon M)$ 再积分。因 $\nu(q),\kappa$ 在小长度上为 $O(\Lambda^2)$，与范数 $O(\epsilon^{-1/2})$ 的小长度误差配对均趋零。具体地 $Z_r$ 在 $(0,C\epsilon]$ 上乘 $\Lambda^2$ 后范数为 $O_r(\epsilon^{3/2})$，用 (1) 的定义及 $v_r$ 的有界范数。大长度上与 $\kappa Z_q$ 配对时 $q\ne0$。因此可将 $\ell1$ 在这种配对中换成 $-2Z$。标量输出 [接触 (4)–(5)](contact.md) 给
$$
  \frac{\langle Z,\nu(q) Z_r\rangle}{q^2}
     =\frac{\langle Z,\nu(r) Z_q\rangle}{r^2},\qquad
                           \langle Z,Y\rangle=2B.                   \tag{3}
$$

把自旋二式 (4) 除以 $(s+iM)^2$，积分取实部。左边不含比例的常项和右边比例展开中的常项由 (3) 消去。余项的精确因子是
$$
 \Re\left[\left(\frac{(s-iM)^2}{(s+iM)^2}-1\right)[T]_-\right]
     =-4s\left(
         \frac{2sM^2}{(s^2+M^2)^2}J_t^*T+
         \frac{M(s^2-M^2)}{(s^2+M^2)^2}J_w^*T\right).
$$
取 $T=\nu(r)Z_q$，右侧积分恰为 $-4s\Re\langle v'_s,T\rangle$，系数均平方可积。右边的接触项只需
$$
       \int_0^\infty\Re\frac{a}{(a+iM)(s+iM)^2}\,dM=I_s(a).
$$
例如 $s>0$ 时用 $1/(s+iM)^2=\int_0^\infty x e^{-sx-iMx}dx$ 和 $a/(a+iM)$ 的单侧指数变换，在整个实轴作 Plancherel，再取一半。$s<0$ 由反射。得 (2)。

在 (2) 令 $q=1$，除以 $r^2$ 后取 $r\to0$ 得 $2\Re\langle v'_1,Y\rangle=\pi D/4$。由伸缩 $\|\Lambda Z_s\|^2=s^{-1}\|\Lambda Z_1\|^2$ 对 $s>0$ 成立。其导数可在图范数内取，因 [接触 (3)](contact.md) 中 $s$ 在一附近时质量波的长度表达对 $s$ 的导数乘一次长度后统一可积于平方范数。$\partial_s Z_s=-v'_s$，故第一式得证。改在 (2) 取 $r=1,q\to0$ 得 $\Re\langle v'_1,N\rangle=-\pi u/16$。

最后把自旋二式 (5) 除以 $1+M^2$，取实积分。因 $(1+iM)^2/(1+M^2)$ 是一次旋转，左槽系数给 $2v_1-Z$，即
$$
   \tfrac12\Re\langle 2v_1-Z,Y\rangle
       -\Re\langle 2v_1-Z,N\rangle=-(D+u)\pi/4 .
$$
右侧用 $\int_0^\infty(1+M^2)^{-2}dM=\pi/4$。代入 (3)、$Z_1=Z-v_1$ 和第一式便得 (1) 的余式。

## 能量的分解

额外引入 [调和能量 (2)](harmonic.md)。写 $A=\pi D/4$，$D>0$，$\eta=u/D$。定义
$$
       \mathcal R_*(M)=\frac{(1+iM)^2}{(1-iM)^2},\qquad
                      V=(1+M^2)^{-1}\big(v_1+\eta(v_1-2v'_1)\big).
$$
令 $\Pi$ 为 $J_t,J_w$ 两个像的联合正交投影。则
$$
 \begin{split}
   [N-V]_-&=\tfrac12 \mathcal R_*(M)[Y]_+,\\
   \|(1+M^2)^{1/2}V\|^2 &= A(1+\eta+\eta^2),\\
   \Re\langle (1+M^2)^{1/2}V,(1+M^2)^{1/2}N\rangle
              &=(1+\eta)B+A(\eta/2+\eta^2).                        \tag{4}
 \end{split}
$$
首式用 $[V]_- = D/((1+iM)(1-iM)^2)+u/(1-iM)^3$ 和 (5)。第二式可直接按 $[V]_-$ 的平方模积分，权为 $(1+M^2)/D$，交叉项用 $\int_0^\infty (1-M^2)(1+M^2)^{-3} dM=\pi/8$。第三式由 (1)。于是对 $E(T)=\|(1+M^2)^{1/2}T\|^2$ 有
$$
        2B-E(\Pi N)
         = A-\tfrac14 E(\Pi Y)-2\eta B-A\eta^2 .                   \tag{5}
$$
左边及右边前两项之差分别非负，见[调和能量 (2)](harmonic.md)。若 $\eta=0$，两份投影能量距各自上界的差相等。这仍未排除 $B>0$。

**核验边界。** (1)–(5) 是有理接触及相应能量输入下的推导，未声称压缩色散式已足够。08 的[抽象例](../20261211-ising-c4-08-even-spectrum/helicity/example.md)在所给零原子和小长度条件下也会给 $C(r)=-Dr/(r+iM)$，即 $u=0$。能量条件与那一具体测度实现的冲突另见 [双原子](angle.md)。
