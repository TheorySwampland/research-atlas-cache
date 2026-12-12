# 五次远端磁荷在一枚指定站的导数

所引手稿均按候选输入使用。t13s [六点 (1)–(3)](../../20261211-tangent-uniqueness/field/wedge/six.md)有同窗积分的双侧估计，其逐点上盖涉及最小三点直径，固定一标的下盖直接来自一份 Jensen 不等式。本页补上固定标不在最近三点内时所需的另一项。用于[逐点损失](marked.md)。

## 结论

任一枚实际切线 $Z$ 的任意正单位，$h\ge0$ 为有界紧支体窗。用[损失稿](deficit.md)中的 $M_j(h)=(-1)^j[s^{2j+1}]Q_Z(s h)$，$j$ 为正整数。固定点导数按密度记。令 $K$ 为径向二点，$d$ 表欧氏直径，记
$$
 \begin{aligned}
 k(x,y,z)&=K(d(x,y,z)),&
 V(x)&=\iint k(x,y,z)h(y)h(z)\,dy\,dz,& M&=\sup_x V(x),\\
 I(x)&=\iint k(x,y,z)V(y)h(y)h(z)\,dy\,dz .
 \end{aligned}
$$
用 $N_j(x)=DM_j(h)[\delta_x]$。则
$$
 \boxed{\qquad
     N_1(x)\asymp V(x),\qquad
     N_2(x)\asymp V(x)^2+I(x),\qquad
     N_3(x)\le C M N_2(x).
 \qquad}                                                            \tag{1}
$$
常数不依赖测试和场单位。因此若两条实际切线的二点核双向可比，$N_2$ 的比也逐点双向可比。这里不要求所有六标在任意构形都已有对应的逐点下盖。

## 两种小团

对五枚互异标签，记
$$
          W(x_1,\ldots,x_5)=D^5 Q_Z(0)[\delta_{x_1},\ldots,\delta_{x_5}] .
$$
它是去掉一条远腿的六点累积量，逐点非负。$R$ 是五标直径，$r$ 是最小三标直径。由[六点上盖 (2)](../../20261211-tangent-uniqueness/field/wedge/six.md)，$W\le C K(R)K(r)$。补证存在固定 $\eta>0$，有
$$
         r\le\eta R\qquad\Longrightarrow\qquad
                      W\ge c K(R)K(r).                             \tag{2}
$$
以下采用 t13s 的[归一局部插入 (1)、(4)](../../20261211-tangent-uniqueness/field/wedge/cluster.md)及其开壳、远端磁泛函和有号首项前件。用形式幂 $t_i^2=0$，令
$$
           U_I=[t_I]\frac{\prod_{i\in I}(1+t_i Z(x_i))}
                           {E\prod_{i\in I}(1+t_i Z(x_i))}.
$$
$U_I$ 对非空 $I$ 零均值，$W=\mathcal L(U_{\{1,\ldots,5\}})$，其中 $\mathcal L$ 为远端磁泛函。$U_{\{i\}}=Z(x_i)$ 简记为 $Z_i$，$\mathcal L(Z_i)=1$。由[三标远系数 (1)](../../20261211-tangent-uniqueness/rigidity/vertex.md)，$|I|=3$ 时
$$
            -\mathcal L(U_I)\asymp K(d(I)).
$$
对这类 $I$ 和另一个点 $a$，$E[Z_a U_I]\le0$，因该量是四点累积量。$g(l)=\sqrt{K(l)}$。

### 四标在一起

若有四标 $A$ 的直径 $b\le\epsilon R$，$\epsilon>0$ 充分小，余下单标为 $a$，则最小三标都在 $A$ 中。对 $a$ 取一次导数给
$$
      W=\mathcal L(Z_a U_A)
            -\sum_{\substack{B\subset A\\ |B|=1,3}}
                       E[Z_a U_B]\mathcal L(U_{A\setminus B}).
                                                                    \tag{3}
$$
减号后的每项带上负号均非负。取 $A\setminus B$ 为最小三标，所得一项至少 $c K(R)K(r)$。

$U_A$ 在尺度 $C_0 b$ 的壳上有上盖 $C K(b)K(r)$ 的零均值偶代表，见归一插入稿 (1)。再投至尺度 $c_0R$ 的壳时，由[偶混合 (2)–(3)](../../20261211-tangent-uniqueness/thermal/even.md)多得 $C(b/R)^\xi K(R)/K(b)$，$\xi>0$ 固定。在原格上用 (2) 对任意外壳一阶测试即得上确界版本，强度与尺度换元后传到开壳，亦即归一插入稿 (3) 的偶行保留严格幂。将 $Z_a$ 投到自己的不交壳，付 $C g(R)$，$\mathcal L$ 在外围付 $C/g(R)$。所以 (3) 第一项绝对值至多 $C\epsilon^\xi K(R)K(r)$。固定充分小 $\epsilon$ 即处理此种情形。

### 三标在一起

若每个四标直径都超过 $\epsilon R$，令 $A$ 为达到 $r$ 的三标，$B$ 为余下两标 $a,b$。取 $\eta\ll\epsilon$。于是 $A$ 到 $a,b$ 的距离分别至少 $\epsilon R/2$，$a,b$ 之间允许距离任意小。用归一插入稿的分组恒等式，将两组各自的归一权相乘，再除以该乘积的均值。含有完整 $U_A$ 的部分恰为
$$
       \mathcal L(U_A U_B)-E[U_A Z_a]\mathcal L(Z_b)
                             -E[U_A Z_b]\mathcal L(Z_a).          \tag{4}
$$
这里 $U_B=Z_a Z_b-E Z_a Z_b$，没有单独支付一个可能无界的 $E Z_a Z_b$。其它各项都把 $A$ 拆成单标和双标。在尺度 $c_\epsilon R$ 上每个单标付 $C_\epsilon g(R)$，每个双标付 $C_\epsilon K(R)$。若 $a,b$ 彼此很近则合到同一小壳，双标用归一插入稿 (1)，相隔固定比例以上则分别投影。每项都有一次 $\mathcal L$，付 $C/g(R)$。共五枚标签，故所有这些项之和的绝对值至多 $C_\epsilon K(R)^2$。

在 (4) 中把 $U_A$ 换为 $\mathcal L(U_A) Z_c$，$c$ 取 $A$ 中任一个点。在尺度 $C_0 r$ 先投影，两者之差为奇、磁荷零、上盖 $C g(r)K(r)$。由[有号首项 (2)](../../20261211-tangent-uniqueness/higher/signed.md)再投至 $c_\epsilon R$，该差付 $C_\epsilon (r/R)^\xi g(R) K(r)$，因此 (4) 的总误差至多 $C_\epsilon (r/R)^\xi K(R)K(r)$。代换后的 (4) 为
$$
                         \mathcal L(U_A)\mathcal L(U_{\{c,a,b\}})
                                     \ge c'K(r)K(R).
$$
正下盖来自两项三标。因 $K(R)/K(r)\le C(r/R)^{2\alpha}$，$\alpha>0$，可以在 $\epsilon$ 已定后选足够小的 $\eta$，得 (2)。这些局部代换都可先对互离窄窗作，再送宽度到零。外端的代表在其余全部标签外一圈取，故有号首项的误差也适用于含 $\mathcal L$ 的项。

## 固定一标后的积分

$N_1$ 的比较即三标结论。$N_2$ 是 $W(x,y_1,\ldots,y_4)$ 对 $h^{\otimes4}$ 积分后除以 $4!$。上盖用[三点树 (3)](../../20261211-tangent-uniqueness/field/wedge/tree.md)，两条三元边共用恰一枚标签，按共用标是否为 $x$，积分恰为 $V(x)^2$ 或 $I(x)$。下盖先用[六点稿 (3)](../../20261211-tangent-uniqueness/field/wedge/six.md)的固定标 Jensen，得 $N_2(x)\ge c V(x)^2$。

$I(x)$ 的被积核为 $k(x,y_1,y_2) k(y_1,y_3,y_4)$，至多 $C K(R)K(r)$，因两边至少一边直径不小于 $R/2$。若 $r\le\eta R$，由 (2) 控制。若 $r>\eta R$，所需上盖已是 $C_\eta K(R)^2$，逐点至多 $C_\eta k(x,y_1,y_2)k(x,y_3,y_4)$，积分由第一份 Jensen 下盖支付。这就给出第二式。

最后对七枚标签的三元树，从指定 $x$ 为根生长，选一条末边，其两枚新标都是叶。积分该二标至多付 $M$，剩下两边由上文的 $V(x)^2+I(x)$ 控制，得第三式。每一棵有根树的核也可由每条边两枚新标之间的二点控制，配对互不交，故积分可积。对指定点 $x$，去碰撞带及 $x$ 的移动都可用这些共同可积函数，因而给出连续版本。
