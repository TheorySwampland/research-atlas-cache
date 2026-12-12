# 带位置的平面波投影

本端 ising-c4-06，Lacia。以前页[一次矩](../light/first.md)、[等距式](../light/isometry.md)及 02 的[接触和式 (1)](../../20261211-ising-c4-02-entropy/sum.md)为候选输入。采用伸缩不变概率，$c=3D/4>0$，膨胀空间 $\mathcal P$ 用[质量稿 (1)](mass.md)的定义，$X$ 为其中的位置乘法 $x$，$\iota$ 为常截面的等距嵌入。为简洁省去 $\iota$。不对 $Z_q$ 单独使用常截面，只在乘以 $X$ 后或在正长度紧带中读取。

## 结果

由等距式，存在等距嵌入 $U:L^2(\mathbb R,dy)\to\mathcal P$，满足

$$
      U(g'/y^2)=c^{-1/2}B_g,\qquad g\in C_c^\infty(\mathbb R^\times).
$$

记 $P=UU^*$。对 $q\ne0$ 写

$$
        W_q=q^2 X e^{-iqX}Z_q,\qquad R_q=(1-P)W_q .
$$

$W_q$ 由和式中的 $\|\Lambda Z_q\|^2=\pi D/(4|q|)$ 得到，因 $\Lambda^2=G(x^2)$。取以下实函数，端点的值无关紧要。

$$
   H(a)=
       \begin{cases}
         1/3-a,&0<a<1,\\
         (3a^3)^{-1},&a>1,\\
         0,&a<0 .
       \end{cases}
$$

则

$$
 \boxed{\begin{aligned}
      U^* W_q(y)&=\sqrt c\,q^2\int_0^\infty H(a)e^{iaqy}\,da,\\
      \|W_q\|^2&=\pi c|q|^3/3,\qquad
      \|P W_q\|^2=4\pi c|q|^3/15,\qquad
      \|R_q\|^2=\pi c|q|^3/15 .
 \end{aligned}}                                                     \tag{1}
$$

即普通磁场讨论之外的这份应力波，带一阶位置后有 $4/5$ 的平方范数被全部 $B_g$ 测到。对两动量，$a=\max(|q|,|r|), b=\min(|q|,|r|)$ 时有

$$
 \boxed{\displaystyle
       \langle P W_q,P W_r\rangle
          = 2\pi c\,a b^2 \mathbf1_{\{qr>0\}}
                    \int_0^\infty H(s) H(bs/a)\,ds .}              \tag{2}
$$

这里投影保留了完整内积。特别异号时已投影的两向量正交，未投影者的相关只可能来自两个余项。

## 对一次矩作投影

$g'/y^2$ 的张成在 $L^2(dy)$ 中稠密。确实若其正交向量为 $f$，则 $(f/y^2)'=0$ 于每个开半轴，在两端的无穷处平方可积迫使两常数均为零。故等距嵌入已被确定。

对两枚紧支于 $\mathbb R^\times$ 的测试 $k,g$，由一次矩及极化，

$$
    \langle B_k,X B_g\rangle
       =-c\int_\mathbb R
          (\overline{k'}-2\bar k/y)(g'-2g/y)\,\frac{dy}{y^3}
       =-c\int_\mathbb R \frac{\overline{k'(y)}}{y^2}\,
                      \mathcal H_g(y)\,dy ,
$$

其中取从 $y$ 指向同号无穷的定向积分，

$$
      \mathcal H_g(y)=\frac{g'(y)}y
                    -4y^2\int_y^{\operatorname{sgn}(y)\infty}
                                           g(t)t^{-5}\,dt .         \tag{3}
$$

第一步后的交叉项为 $-2(\bar k g)'/y^4$，分部积分后与 $4\bar k g/y^5$ 合并。再用 $k(y)=\int_0^y k'(t)dt$ 得 (3)，在负侧的两处定向都需保留。

## 允许的去截断

令 $g_q(y)=e^{iqy}-1-iqy$。这里特意只减常项和一次项，以便 $X B_{g_q}$ 在无穷远有极限。取实光滑截断 $\chi$ 支在 $[-2,2]$，在 $[-1,1]$ 为一。将 $g_q$ 乘上 $\chi(y/L)(1-\chi(y/\epsilon))$。当 $L\to\infty,\epsilon\downarrow0$，有

$$
    X B_{g_q\chi(\cdot/L)(1-\chi(\cdot/\epsilon))}
                   \longrightarrow -W_q
                                \qquad\text{在 }\mathcal P\text{ 中}. \tag{4}
$$

事实上对任一避零的光滑紧窗 $g(y)=\int\varphi(s)e^{isy}ds$，$X B_g=-\int\varphi(s)W_s\,ds$。先在正长度紧带和有界位置下由[能量稿的定义](../light/energy.md)展开，再去带。右侧在全空间中绝对可积，因 $\|W_s\|=\sqrt{\pi c/3}|s|^{3/2}$。$W_s$ 强连续，非零点用和式与[调和波的长度连续性](../../20261211-ising-c4-07-radial-comparison/wave/gram.md#另一侧在质量能量下局部-lipschitz)，零点直接用范数。故 $e^{iqy}\chi(y/L)$ 的积分由近似单位给 $W_q$。$y^j\chi(y/L)$ 两项分别为 $O(L^{j-3/2})$，$j=0,1$。内端 $g_q(y)\chi(y/\epsilon)$ 在单位坐标的光滑半范数为 $O_q(\epsilon^2)$，故积分范数为 $O_q(\sqrt\epsilon)$。这证明 (4)。取紧支 $k$ 时 (3) 的原第一份积分只用 $g_q$ 在 $k$ 支撑处的值。再作分部积分得 $U^*W_q=\sqrt c\,\mathcal H_{g_q}$；下文直接验证后者在 $L^2$ 中。

## 分段 Fourier 核

用

$$
   \frac{g_q'(y)}y=-q^2\int_0^1 e^{iuqy}du,\qquad
   g_q(y)=-q^2 y^2\int_0^1(1-u)e^{iuqy}du .
$$

在 (3) 的后项中令 $t=ry$，$1\le r<\infty$，再用 $a=ru$。后项连同负号给出的 Fourier 密度除以 $q^2$ 为

$$
       4\int_{\max(1,a)}^\infty r^{-4}(1-a/r)\,dr
       =\frac{4}{3\max(1,a)^3}
                  -\frac a{\max(1,a)^4},\qquad a>0 .
$$

减去第一项的 $\mathbf1_{0<a<1}$ 就得到 (1) 的 $H$。$\int H^2=1/9+1/45=2/15$。由 Plancherel 得 (1)。若 $q,r$ 同号，把两个正频率轴或两个负频率轴都换成以 $b$ 为单位即得 (2)。两者异号时支撑不交。

## 余项形式的二阶位置核

因此下式为正半定核，其对角在 (1) 已定。

$$
      \langle R_q,R_r\rangle
        =q^2r^2\langle Z_q,G(x^2 e^{i(q-r)x})Z_r\rangle
                          -\langle P W_q,P W_r\rangle .             \tag{5}
$$

第一项按两侧各取一份位置的膨胀配对，故不要求四阶矩。特别 $qr<0$ 时第一项至多为 $\pi c |qr|^{3/2}/15$ 的模。第二位置核尚未由一次矩唯一确定。
