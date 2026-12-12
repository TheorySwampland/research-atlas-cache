# 位置余项的光滑代表与正半定条件

本端 ising-c4-06，Lacia。沿用[平面波投影](projection.md)、[三变量式](triple.md)及其候选输入。另用 [02 两动量核给出的去截断](../../20261211-ising-c4-02-entropy/pairing.md#取去掉二阶的平面波)及[长度表达 (3)](../../20261211-ising-c4-02-entropy/contact.md)。$P=UU^*$，$X$ 为膨胀位置，$j$ 不在本页使用。记 $q\ne0$，

$$
    V_q=e^{-iqX}v'_q,\qquad
    L_q=X e^{-iqX} Z_q,\qquad C_q=(1-P)L_q .
$$

此前的 $W_q=q^2 L_q$。令 $A=\pi D/4=\pi c/3$。

## 第二个投影

令 $H_0(t)=\mathbf1_{\{t>0\}}\min(1,t^{-3})/3$，与上游质量截断无关。则

$$
 \boxed{\begin{aligned}
      U^*V_q(y)&=-i\sqrt c\int_0^\infty H_0(t)e^{itqy}dt,\\
      C_q&=i(1-P)V_q,\qquad
      \|C_q\|^2=A/(5|q|).
 \end{aligned}}                                                     \tag{1}
$$

因此余项在任一不穿零的动量段上有一次强连续导数，虽然 $L_q$ 未必有。更精确地，

$$
 \boxed{\begin{aligned}
      \|C'_q\|^2
         &=\|\Lambda v'_q\|^2-\frac A{5|q|^3},\\
      \|\Lambda v'_q\|^2
         &=\frac{A-4F(1,0,-1)}{|q|^3},\qquad
      F(1,0,-1)\le 3A/16 .
 \end{aligned}}                                                     \tag{2}
$$

## 证明

按 02 的去截断，$e^{-iqX}Z_q-Z$ 在膨胀空间等于

$$
          -\sqrt c\,U\!\left(
             \frac{i(e^{iqy}-1)}{qy^2}+\frac1y
                       \right).
$$

右侧括号在零点可连续补值。对 $q$ 作一阶导数。左侧为 $-iL_q-V_q$。取一份固定 $q$ 的 $Z_q$，平面波的差商用 $|X Z_q|$ 的二次可积性，另一项用 $v_q$ 本身的可微性；因此可强微分。右侧的标量括号是 $y^{-1}(1-\int_0^1 e^{itqy}dt)$，导数 $-i\int_0^1 t e^{itqy}dt$ 在 $L^2(dy)$ 连续，由 Plancherel 和伸缩即可。取 $1-P$ 的分量给 (1) 第二行，取 $U^*$ 并用[投影 (1)](projection.md)的 $H$，因 $H_0(t)=H(t)+t\mathbf1_{0<t<1}$，得到第一行。

$Xv'_q$ 在膨胀空间连续，由其二次范数 $\|\Lambda v'_q\|$，以及参考长度表达中两项对参数求导后乘长度的二次连续性。故 $V_q'=e^{-iqX}(v''_q-iXv'_q)$ 强连续。质心零杀去交叉项，直接在质量变量积分得

$$
         \|V'_q\|^2=\|\Lambda v'_q\|^2+\|v''_q\|^2,\qquad
         \|v''_q\|^2
              = D\int_0^\infty\frac{4m^2}{(m^2+q^2)^3}\,dm
              =\frac A{|q|^3}.
$$

$q>0$ 时，(1) 第一行的 Fourier 密度除去常数为
$\mathbf1_{0<t<q}/(3q)+q^2\mathbf1_{t>q}/(3t^3)$。在 $t=q$ 连续，故 $q$ 导数的二次范数平方为 $q^{-3}(1/9+4/45)=1/(5q^3)$。负数由反射。乘回 $2\pi c$ 并从 $\|V'_q\|^2$ 扣去，得到 (2) 第一行。

对[三变量 (2)](triple.md#两个二阶核)第一式在 $p=r=q>0$ 作双差商，正则项的混合导数为 $A/q^3$，余项因带 $(p-r)^2$ 只用 $F$ 的连续性，贡献 $-4 F(1,0,-1)/q^3$。左侧即 $\|\Lambda v'_q\|^2$。最后由 $\|\Lambda Z_q\|^2=A/q$ 的一阶导数和 Cauchy 得 $\|\Lambda v'_q\|^2\ge A/(4q^3)$，给出 (2)。

## 余项的两个实核

取 $t=e^{-|s|}$，在整条对数轴令

$$
 \begin{aligned}
    R_+(s)&=\frac A{10}(5t^{3/2}-3t^{5/2})
                      +2\sqrt t(1-t)^2 F(1,1-t,-t),\\
    R_-(s)&=2\sqrt t(1+t)^2 F(1,1+t,t),\\
    L_+(s)&=\frac{8A t^{3/2}}{(1+t)^3}
                      +2\sqrt t(1-t)^2 F(1,0,-t),\\
    L_-(s)&=2\sqrt t(1+t)^2 F(1,0,t).
 \end{aligned}                                                      \tag{3}
$$

四个函数均为实偶函数，按[三变量 (1)](triple.md)有 $O(e^{-|s|/2})$ 上盖。对每个实频率 $\xi$，

$$
 \boxed{\qquad
     \widehat R_+(\xi)\ \ge\ |\widehat R_-(\xi)|,\qquad
     \widehat L_+(\xi)\ \ge\ |\widehat L_-(\xi)| .
      \qquad}                                                      \tag{4}
$$

确实令 $a=\max(|p|,|r|), b=\min(|p|,|r|)$，$s=\log(|p|/|r|)$。则 $\sqrt{|pr|}\langle C_p,C_r\rangle$ 正是 (3) 中 $R_{\operatorname{sgn}(pr)}(s)$。计算时将[投影 (2)](projection.md)除以 $p^2r^2$，再用

$$
              \int_0^\infty H(u)H(tu)\,du=-t/6+3t^2/10
                                  \qquad(0<t\le1).
$$

可先把 $H(tu)$ 换成 $1/3-tu$ 得 $-t/6$，再于 $u>1/t$ 补上 $t^2(1/45-1/18+1/3)$。用[三变量 (2)](triple.md)第二式扣掉投影，即为所称 $R$。同样 $\sqrt{|pr|}\langle\Lambda Z_p,\Lambda Z_r\rangle=L_{\operatorname{sgn}(pr)}(s)$。各取两种符号的和与差得到四个正半定卷积核，用任意紧支光滑窗的 Fourier 配对即得 (4)。

此外 $R_+-R_-$ 和 $R_++R_-$ 有二阶连续导数，由 (1) 的强微分对 Gram 核的两个槽分别作一次即可。$L_+,L_-$ 在实轴为实解析函数，因[长度表达](../../20261211-ising-c4-02-entropy/contact.md)在每个不穿零的实动量段可逐项解析延拓，再乘一次长度仍绝对二次收敛。

## 一个单边上盖

$Z_p-Z_{-p}$ 恰为两倍 $J_w[Mp/(M^2+p^2)]$。因此正弦参考空间的[截锥尾比较](../../20261211-ising-c4-08-even-spectrum/parabola.md)给

$$
     \widehat L_+(\xi)-\widehat L_-(\xi)
         \le \widehat{\left(\frac{8A t^{3/2}}{(1+t)^3}\right)}(\xi).
                                                                    \tag{5}
$$

确实正弦变换后取 $\sqrt p$ 倍长度波 $\sqrt{\pi/2}\,p^{3/2}e^{-p\lambda}$，先只读 $J_w$ 一列。乘长度后的两波内积为 $\pi D (pr)^{3/2}/(p+r)^3$，用到 $\int_0^\infty\lambda^2e^{-(p+r)\lambda}d\lambda=2/(p+r)^3$。对任意有限线性组合，尾比较保证物理 $\Lambda$ 范数不超过参考长度范数。用正负径向波之差，左侧核为 $2(L_+-L_-)$，右侧为四倍上述参考核，得到 (5)。在对角还给

$$
                   0\le F(1,0,1)\le A/8 .
$$

上盖用 $|L_-(0)|\le L_+(0)$。这些核限制尚未排除 $F(1,0,0)>0$。
