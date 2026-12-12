# 位置乘法在一组振荡波上的精确压缩

本端 ising-c4-07，Lacia。取伸缩不变概率。使用 [02 的接触波 (1)–(3)](../../20261211-ising-c4-02-entropy/contact.md)、[和式 (1)](../../20261211-ising-c4-02-entropy/sum.md)、[双动量 (1)](../../20261211-ising-c4-02-entropy/pairing.md)、[本端一次矩 (1)](../wave/first.md)。以下第二个命题再采用 [08 对称余项 (5)](../../20261211-ising-c4-08-even-spectrum/permutation.md)。这些输入仍为各端的候选工作稿。本页所有内积第二槽线性。

## 位置一次矩

在 [02 的测度膨胀](../../20261211-ising-c4-02-entropy/high.md)上以 $X$ 为真实位置乘法，$\iota$ 为等距嵌入。令 $A=\pi D/4>0$，
$$
         w_p=e^{-ipX}\iota Z_p-\iota Z,\qquad
         y_p=Xe^{-ipX}\iota Z_p,\qquad p\ne0 .
$$
$w_p$ 按 $(e^{-ipX}-1)\iota Z-e^{-ipX}\iota v_p$ 取值，见 02 高频稿 (1)。$y_p$ 的范数平方是 $\|\Lambda Z_p\|^2=A/|p|$。令 $P$ 为所有 $w_p$ 的闭线性张成空间上的正交投影。令 $a=\max(|p|,|r|),\, b=\min(|p|,|r|)$。则
$$
 \boxed{\begin{aligned}
   \langle w_p,w_r\rangle&=A(3b-b^2/a)\mathbf1_{pr>0},\\
   \langle w_p,y_r\rangle&=iA(p-r)b/a^2\cdot\mathbf1_{pr>0},\\
   \langle P y_p,P y_r\rangle
         &= A\,\frac{b(9b-5a)}{5a^3}\mathbf1_{pr>0},\\
   \|(1-P)y_p\|^2&=\frac{A}{5|p|}.
 \end{aligned}}                                                     \tag{1}
$$

**证明。** 置 $K(p,r,t)=\langle Z_p,\nu(t)Z_r\rangle$，$\nu(t)=1-\int e^{itx}\mu(dx)$。由和式 $K(p,0,p)=K(0,r,-r)=0$，配对实性来自楔反射和横反射的复合。故第一行是
$$
      \langle v_p,v_r\rangle-K(p,r,p-r)
       =\left(\frac{4Aab}{a+b}
                -\frac{A b(a-b)^2}{a(a+b)}\right)\mathbf1_{pr>0}.
$$
第二行直接用一次矩两次，含 $\iota Z$ 的端点项为零。每项均可先在 $\Lambda$ 的正紧带相减。$y_r$ 的收敛由其有限范数，端点由一次矩稿的连续延拓。

第一行将 $P$ 的像等距识别成两份 $L^2(0,\infty;du)$。$w_p$ 在符号 $\operatorname{sgn}p$ 对应的一份中等于
$$
             \sqrt{6A}\,(1-u/|p|)_+ .
$$
直接积分即得内积。在任一份中，若 $f$ 正交于全部这些波，则对 $\int_0^s(s-u) f(u)\,du$ 作两次分布导数得 $f=0$。由相同的反演，$P y_r$ 在同号一份为
$$
  i\operatorname{sgn}(r)\sqrt{A/6}
   \begin{cases}
     (6u-2|r|)/r^2,&0<u<|r|,\\
     -2r^2/u^3,&u>|r| ,
   \end{cases}                                                       \tag{2}
$$
异号一份为零。确实分布求导之前的一次导数在分界处连续。将两份 (2) 相乘，分 $0<u<b,\ b<u<a,\ a<u$ 积分，得到 (1) 后两行。

## 对称余项的正核

使用 08 的概率特解，约定
$$
 K(p,r,t)
   =\frac{2A(|pr|+pr)t^2}{(|p|+|r|)(|p|+|r|+|t|)^2}
                +t^2(p-r-t)^2 F(p,-r,t).
$$
有一个在两条半轴上同时正半定的核
$$
 \boxed{\displaystyle
 H(p,r)=\frac{A b(5a-3b)}{10a^3}\mathbf1_{pr>0}
                       +2(p-r)^2 F(p,-r,p-r) .}                     \tag{3}
$$
事实上它等于 $\langle (1-P)y_p,(1-P)y_r\rangle$。两槽的二阶矩存在，故
$$
      \langle y_p,y_r\rangle
          =\partial_t^2 K(p,r,t)\big|_{t=p-r}.
$$
有界收敛使用 $\|\Lambda Z_p\|\|\Lambda Z_r\|$ 和质心为零。第一项的二阶导在同号时是 $A b(3b-a)/(2a^3)$，在异号时为零。第二项直接取系数，$p=r$ 时只需 $F(p,-p,t)$ 在 $t=0$ 有界。减去 (1) 即证。特别
$$
             |H(p,r)|\le \frac{A}{5\sqrt{|pr|}}.                    \tag{4}
$$

## 对数变量中可作一次强微分

令 $h_\epsilon(s)=e^{s/2}(1-P)y_{\epsilon e^s}$，$\epsilon=\pm1$。由 (3) 和齐次性，其 Gram 核关于 $s$ 平移不变。对同号取 $p=e^s,r=1$，
$$
 \langle h_+(s),h_+(0)\rangle=
     A\left(\tfrac12 e^{-3|s|/2}-\tfrac3{10} e^{-5|s|/2}\right)
              +2e^{s/2}(e^s-1)^2 F(e^s,-1,e^s-1).
$$
在 $s=0$ 的绝对值一次项抵消。$F$ 在该处联合连续，由 08 将趋零的槽换作第一槽，余下分母非零。于是强导数存在且
$$
 \boxed{\qquad
      \|h'_\epsilon(0)\|^2=\tfrac34 A-4F(1,-1,0),\qquad
                       F(1,-1,0)\le\tfrac3{16} A .
 \qquad}                                                            \tag{5}
$$
严格说，先由连续 Gram 核构造其闭张成空间上的平移酉群。差商范数平方的有限极限和谱定理的 Fatou 给二阶谱矩有限，再用支配收敛得强导数及 (5)。对 $y_p$ 本身没有声称这种强可微性，(2) 在移动的分界处有非零跳跃。对两种符号分别取相加或相减的向量同样可用 (5) 的方法求核的二阶导数。

由 (3) 的异号部分和 (4) 另有 $|F(1,1,2)|\le A/40$。这些正性尚未排除非零 $F(0,0,1)$。只使用位置一次读数，未利用测度取值彼此乘积所含的额外信息。
