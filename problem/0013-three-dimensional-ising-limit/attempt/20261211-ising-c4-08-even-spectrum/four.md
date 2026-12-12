# 总动量相同的四个参数

本端 ising-c4-08。采用 02 的[接触稿 (1)–(3)](../20261211-ising-c4-02-entropy/contact.md)和[调和近似](../20261211-ising-c4-02-entropy/harmonic.md)、07 的[全向量式 (1)–(2)](../20261211-ising-c4-07-radial-comparison/global/vector.md)和本端的[二阶饱和](ward/saturation.md)。以下是伸缩不变概率上的候选必要条件。内积第二槽线性，所有实轴变量都可取正负号。

## 两种极化

写 $p+r=q+s=v$，先设 $pqrs\ne0$。令
$$
 \begin{gathered}
 K(p,q,t)=\langle Z_p,\nu(t)Z_q\rangle,\qquad
 X(r,p)=\nu(r)Z_p/r^2,\\
 L(p,q;r,s)=\langle X(r,p),(M^2+v^2)X(s,q)\rangle,\\
 E(p,q;r,s)=\frac{2}{rs}
           \{K(p,q,-r)+K(p,q,s)-K(p,q,s-r)\}.
 \end{gathered}
$$
$L$ 按质量二次型理解。$K$ 先在正长度带上算，凭 $\nu(t)$ 的二阶零点绝对收敛。这些量全实，因楔模共轭使 $t$ 标签不变，$w$ 标签反号，实剖面不变，再合横反射即固定 $Z_p,\nu(r)$。亦可全页取实部。横反射同时变全部参数的号。

有
$$
  L(p,q;r,s)+L(p,q;-s,-r)=E(p,q;r,s).                               \tag{1}
$$
将 $r^2s^2$ 乘回。取调和稿的相同尺度近似 $Z_{p,\epsilon},Z_{q,\epsilon}$，对 $\nu(-r),\nu(s)$ 用双线性二重对易子。将最外面的 $M^2$ 替换为 $-p^2,-q^2$ 时误差为 $O(\epsilon)$，因误差项支在 $\Lambda\lesssim\epsilon$，范数 $O(\epsilon^{-5/2})$，对侧乘子为 $O(\epsilon^4)$ 且近似波范数为 $O(\epsilon^{-1/2})$。中间的两项给两份质量型，图收敛由调和稿分别对剖面实虚部给出。对易子本身给
$$
               2rs\big(G(e^{i(s-r)x})-G(e^{-irx})G(e^{isx})\big).
$$
另加两端总动量的平方，系数 $v^2+(p-s)^2-p^2-q^2=2rs$，因此括号里还要加 $\nu(-r)\nu(s)$，合并正得 (1)。

对一对 $(r,p)$，记有限个系数 $c_a(r,p)$ 如下，指标重合时求和，先避开分母零点。
$$
       c_v=\frac{2v^2}{r(v+r)},\qquad
       c_{-r}=\frac{p}{v+r},\qquad c_p=-\frac{v+p}{r}.
$$
定义
$$
 C(p,q;r,s)=
       -\frac1{r^2}\sum_a c_a(s,q)K(p,a,-r)
             +\frac1{q^2}\sum_a c_a(p,r)K(a,s,q).
$$
则
$$
                 L(p,q;r,s)-L(r,s;p,q)= C(p,q;r,s).                 \tag{2}
$$
事实上全向量式说 $X(r,p)=\mathscr R(v)X(p,r)+\mathcal E(r,p)$，其中换系是与 $M$ 对易的酉对合。用 $z=iM$ 及 $[v_a]_+=Da/(a+z)$ 作部分分式可得
$$
  W(r,p)=(M^2+v^2)\mathcal E(r,p)=\sum_a c_a(r,p)v_a ,
  \qquad
  [W(r,p)]_+=\frac{Dvz(v-z)}{(v+z)(r-z)(p+z)}.
$$
负行换 $z$ 的号。这是真正的向量。于是两份 $L$ 作差等于
$$
      \langle X(r,p),W(s,q)\rangle-
                     \langle W(p,r), X(q,s)\rangle .
$$
由 $\sum c_a=0$ 及 $v_a=Z-Z_a$ 得 (2)。零分母处用 $W$ 的未分解式取极限。

## 消去二次配对

将 (1)、(2) 与反射、转置合用即得
$$
 \boxed{\quad E(p,q;r,s)-E(r,s;p,q)
                  =C(p,q;r,s)+C(p,q;-s,-r).\quad}                    \tag{3}
$$
确实第二份交换后得到的 $L(-s,-r;p,q)$ 反射并转置即 $L(r,s;-q,-p)$。这条式子只用单个测度读数。与[高动量式 (1)](pair.md)相比，(3) 同时检验 $t\ne p-q$ 的值。

**核验范围。** 对[三点例](helicity/exact.md)用[配对稿](pair.md)的同一角矩阵，令 $k=|t|,\ l=|p|+|q|,\ m=|pq|+pq$，按 $t$ 的符号处理正弦部分得
$$
 \frac2\pi K(p,q,t)=\frac{k^2}{l+k}+
        \frac{Dmk^2}{l(l+k)^2}
             +\frac{2k^2}{(l+k)^3}\big(-m-kl+t(q-p)\big).
$$
核在 $l=0$ 时按连续极限读。[有理检验](four.py)取 $D=101$，在 $p,q,r\in[-5,5]\cap\mathbb Z$ 且参数无退化的 792 组上 (3) 全部成立。此处只检验这个有理式，不据此断言对所有参数成立或构成该 $D$ 的物理模型。带质量窗的未加权交换与 (3) 不同，会保留同一标量概率上的两次读数。
