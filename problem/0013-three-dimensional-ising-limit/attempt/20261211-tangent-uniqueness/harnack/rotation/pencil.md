# 多条转轴的共同域

采用[有号转动 (1)–(10)](boost.md)、[交线跳项 (1)–(7)](strip.md)、[角向梯度 (1)](lift.md)、[角向型核](regular.md)、[标记位置乘法 (3)](axis.md)及其候选输入。对面内任意有限组直线 $\ell_j$，用 $w_j(y)=\operatorname{dist}(y,\ell_j)$，$L_j=L_{\ell_j}$，$E_j=E_{\ell_j}$。取 $\lambda_j>0$，$\sum_j\lambda_j=1$，$\tau\ge0$。所谓算子和先按非负型和定义。

## 结论

令 $T=\tau A+\sum_j\lambda_j L_j$。则
$$
 \boxed{\begin{aligned}
   \operatorname{Dom}T
      &=\operatorname{Dom} A\cap\bigcap_j\operatorname{Dom} L_j
                                                   &&(\tau>0),\\
   \operatorname{Dom}T
      &=\bigcap_j\operatorname{Dom} L_j               &&(\tau=0).
 \end{aligned}}                                                     \tag{1}
$$
在这些域上 $T$ 等于通常的算子和，并有
$$
   \boxed{\quad
    \tau\|Au\|_2+\max_j\lambda_j\|L_j u\|_2
                     \le C\|T u\|_2 .
          \quad}                                                    \tag{2}
$$
$\tau=0$ 时略去相应项。常数与转轴、夹角、相互距离、项数、权重和实际切线无关。$\operatorname{Dom} A\cap\bigcap_j\operatorname{Dom} L_j$ 是 $A$、各 $L_j$ 及无 $A$ 项的型和算子的算子核。

特别对 $o$ 处相交的任意两条不平行轴，其共同算子域仅依赖 $o$。加上 $\operatorname{Dom} A$ 后，则连 $o$ 也可以改变。这里的相等是集合相等，相应的图范数等价常数允许依赖所比较的两组几何。

## 同时具备几份角向能量

写 $w=\sum_j\lambda_j w_j$。若所有轴重合，用[角向梯度 (1)](lift.md)及[单轴共同域 (1)](axis.md)即可，以下略去。先证
$$
   \mathcal Y=\operatorname{Dom}\sqrt A\cap\bigcap_j\operatorname{Dom}\sqrt{L_j}
     \quad\text{在}\quad
   \mathcal Y_0=\bigcap_j\operatorname{Dom}\sqrt{L_j}
       \quad\text{中按型和范数稠密}.                                  \tag{3}
$$
不能仅由各单轴分别有同一个型核推出 (3)。

令 $u\in\mathcal Y_0$。在交线补集上各 $w_j^{-1/2}E_j u$ 相容。确实对任意离相应两条轴有正距的紧支标记测试 $v$，按角向梯度的闭包，
$$
     \langle E_j u,w_j^{-1/2}v\rangle=\langle u,\delta v\rangle,
                          \qquad \delta=D^* .
$$
这些测试在该区域稠密，各线的 $\mu$ 质量为零。因此定义同一 $b$，满足 $E_j u=\sqrt{w_j} b$，$\|\sqrt w b\|^2=\sum_j\lambda_j\|\sqrt{L_j}u\|^2$。以位置光滑单位分割，可得
$$
                 \langle u,\delta v\rangle=\langle b,v\rangle        \tag{4}
$$
对支撑避开所有轴**共同交集**的标记测试成立。同样适用于位置紧支的 $v\in\operatorname{Dom}\sqrt K$，因其在 $\operatorname{Dom}\delta$ 中，且可在 $E_j$ 的闭包上直接用 $(\sqrt{w_j})^{-1}v$ 配对。切分只用[乘法 (3)](axis.md)。

若轴无共同交点，$\inf w>0$。全部平行时沿共同法线取一维极小值即可；含不平行两条时 $w$ 在无穷远趋无穷。此时 $b\in L^2(\mu)$，(4) 对 $v=D u_F$ 成立，用[投影 (1)](projection.md)及其关于大圆盘截断的型收敛。对 $A$ 的预测算子核测试，得
$$
              |\langle u,A u_F\rangle|\le\|b\|\,\|\sqrt A u_F\|_2 .
$$
故 $u\in\operatorname{Dom}\sqrt A$，由单轴梯度识别 $D u=b$，于是 $\mathcal Y=\mathcal Y_0$。

若有唯一共同交点，移至原点，$w(y)\asymp |y|$，常数现可依赖几何。对 $v=D u_F$，(4) 仍成立。大圆盘之外按前述截断，靠原点把半径 $l$ 处的平滑截断项删去，其散度范数 $O_F(l^{1/2})$，由[仿射分部 (3) 的常数项证明](affine.md)同一计算，对 $F$ 用[投影 (1)、(3)](projection.md)及 $b_F,b_{AF}$ 有界。右侧靠原点按 Cauchy 和 $E M(dy)\lesssim d^2 y$，$\int_{|y|<l}|y|^{-1}d^2y\to0$。对 $v$ 为紧支光滑位置权乘有界预测光滑系数也成立，由散度乘积式，附加项的二次范数由 $M(Q_l)$ 的二次范数控制。

令 $V(h)$ 为水平平移，$\widetilde V(h)$ 为其在标记空间上的酉作用。这里标记平移包括参考窗换元，即 $\widetilde V(h)D u=D V(h)u$，且位置权随点平移。具体对 $v=a(\xi)\chi(y)$ 取
$$
     \widetilde V(h)v=(V(h)a)(\xi)\chi(y-h) D V(h)u_H(y) .
$$
$M^{V(h)H}=|D V(h)u_H|^2 M$ 和水平平移不变性给等距，参考比的相乘性给群律。对紧支位置权强连续，因 $D V(h)u_H$ 由 $A$ 型强连续性趋于 $1$，有界面系数的平移误差由 $\mu$ 的面边际对 $\pi$ 绝对连续性传递，再由稠密性得整空间强连续。$\delta$ 也交织。平移上段的测试仍满足 (4)，因其乘子中多一份正磁窗梯度，局部散度估计及无穷端截断同样适用。

取 $\eta_l$ 为支在半径 $l$ 内、上盖 $C l^{-2}$ 的平滑非负概率密度，令
$$
             u_l=\int\eta_l(h)V(h)u\,dh,\qquad
             b_l=\int\eta_l(h)\widetilde V(h)b\,dh .
$$
后一项先对 $b$ 截去原点邻域再取极限。标记平移的权由正参考比给出，故对固定位置和记录可用 Cauchy，
$$
   |b_l(y)|^2
      \le \left(\int \eta_l(h)|y-h|^{-1}dh\right)
           \int\eta_l(h)|y-h|\,|\widetilde V(h)b(y)|^2 dh .
$$
首项至多 $C/(|y|+l)$。积分并用平移等距即得
$$
        \int (l+|y|)|b_l|^2 d\mu\le C\int |y| |b|^2d\mu .
$$
同一估计用于截断差即可定义极限。由先远离原点并截到紧片、再用标记平移强连续性，得 $\sqrt{|y|}b_l\to\sqrt{|y|} b$ 于 $L^2(\mu)$。将 (4) 平移平均，得到 $\langle u_l,\delta v\rangle=\langle b_l,v\rangle$。其中对固定有界预测及紧支标记测试，$|h|\le l$ 时 $\||y|^{-1/2}\widetilde V(-h)v\|$ 一致有界，近原点用正磁窗相对梯度的一致有界性，远处用等距，因而可由上述截断传递等式。先用 $v=D u_F$ 得 $u_l\in\operatorname{Dom}\sqrt A$，再以紧支标记测试得 $D u_l=b_l$。按单轴梯度 (1)，$u_l\in\mathcal Y$，并在全部角向型中趋于 $u$，证 (3)。

## 距离和的仿射支撑

固定 $\tau>0$。记
$$
        a_y=\tau+w(y),\qquad f_y=\tau+\min(R,w(y)),\qquad R\ge\tau .
$$
把[交线跳项](strip.md)与[有号转动 (3)–(10)](boost.md)中的 $a_y,f_y$ 换成这两个函数后，所有上盖保持，且常数不随角度、权重及项数改变。列出证明中需要改动的全部几何步骤。

1. 令 $l_j(y)$ 是第 $j$ 条轴的有号距离。$a$ 为正的一阶 Lipschitz 函数。对任意 $x$ 有仿射函数
    $$
           G_x(z)=\tau+\sum_j\lambda_j\operatorname{sgn}(l_j(x)) l_j(z),
             \quad G_x(x)=a_x,\quad |G_x(z)|\le a_z,
                       \quad \operatorname{Lip}(G_x)\le1 .
    $$
    在轴上任选该项的符号。对小磁窗取 $g_x=G_x/a_x$，在局部参考计算中取 $g(z)=f_{x_Q}G_{x_Q}(z)/a_{x_Q}$。这些函数给原证明全部正区、速度和斜率界，且不要求 $a$ 可微。
2. $a_z\le h$ 的集合含于某条宽 $C h$ 的带内，常数与项数无关。取单位向量 $n$ 使 $\sum_j\lambda_j|n\cdot\nabla l_j|\ge 2/\pi$，由方向平均可得。令 $l=\sum_j\lambda_j\operatorname{sgn}(n\cdot\nabla l_j) l_j$，则 $|l|\le w$ 且 $|\nabla l|\ge2/\pi$。这就给[条带计数 (3)、(5)](strip.md)中 $v^{-1}$ 的格数。特别两轴接近平行时仍有同样估计。
3. 平面用满足边长 $r_Q\le a_{x_Q}/32$ 的极大二幂格分割，$x_Q$ 为中心。由上一级格失败和一阶 Lipschitz 界，$r_Q\asymp a_y$ 于固定小倍扩大格，各扩大格有界重叠。局部参考窗尺度可取 $a_{x_Q}$。由 $G_{x_Q}$ 的斜率，局部计算在 $d<a_y/16$ 内仍有 $g_z\asymp f_y>0$。其余位置的远端上盖只用 $a_z\le a_y+d$。作先验无穷远求和时，可用 $a_y\le a_0+|y|$，该步只要求有限。
4. $f_y\asymp\min(a_y,R)$，故 $f_y/f_z\lesssim\max(1,a_y/a_z)$、$f_y\le a_y$，且 $\operatorname{Lip}(f)\le1$。局部平方分割和[带权抵消 (6)–(7)](boost.md)中只需这些界和上面的仿射函数。故其 (10) 成立，速度比的条件改成 $|m(y)-m(z)|^2\le C_m\min(1,d^2/(a_y a_z))$。

## 取两次极限

对固定 $\tau>0$，闭型 $\int f|D u|^2d\mu$ 随 $R\uparrow\infty$ 的上确界正是 $T$ 的型，来自[角向型域 (1)](lift.md)。对 $u\in\operatorname{Dom}T$，令 $u_R=(1+L_f)^{-1}(1+T)u$，则 $u_R\to u$、$L_f u_R\to Tu$ 于二次空间。用上一节得到的[共同图估计 (10)](boost.md)，取速度比
$$
               m_0=\tau/a,\qquad m_j=\lambda_j w_j/a .
$$
这两类速度比均一致满足上述振荡条件，因为分子不超过 $a$，分子分母斜率均不超过一。$\sqrt f D u_R$ 弱收敛到 $\sqrt a D u$，这由 $f\ge\tau$、在每个紧片最终等于 $a$ 和总型有界得到。故对 $v\in\mathcal Y$，
$$
    \langle v,L_{fm_i}u_R\rangle
         \longrightarrow
         \begin{cases}
          \tau\langle D v,D u\rangle,&i=0,\\
          \lambda_i\langle E_i v,E_i u\rangle,&i\ge1 .
         \end{cases}
$$
测试域含各 $L_i$ 和 $A$ 的型核，即有界正高度紧支预测的代数。左侧算子像的范数统一由 $C(\|Tu\|+\|\sqrt T u\|)$ 上盖。因 $T$ 在中心化空间有一致正隙，后者至多 $C'\|Tu\|$。于是得到 (1) 在 $\tau>0$ 时的正向包含和 (2)。反向包含由型表示直接成立。

固定各 $\lambda_i$，令 $\tau\downarrow0$。由 (3) 与型的变分定义，$T_\tau$ 强预解收敛至 $T_0$。取 $u_\tau=(1+T_\tau)^{-1}(1+T_0)u$，由 (2) 各 $L_i u_\tau$ 二次有界，弱极限只能是 $L_i u$。故 (1)–(2) 在 $\tau=0$ 也成立，而且 $\mathcal Y$ 中的共同算子域是 $T_0$ 的算子核，因图空间中的线性子空间弱闭包就是范数闭包。对指定 $L_i$，把其余各权重与 $\tau$ 一起趋零，同样的论证仍有统一上盖，因 $\lambda_i\to1$。强预解式极限用 $T_\tau\ge\lambda_i L_i$ 及 $\mathcal Y$ 含 $L_i$ 型核。共同算子域也是 $A$ 的算子核，因为有界正高度紧支预测已是 $A$ 的算子核。

## 交点处的域与原点选择

若两轴相交于 $o$，按 (3) 的证明，在共同型域中面梯度有定义于 $o$ 外的相容版本 $b$，$\int |y-o|\,|b|^2d\mu<\infty$。对另一对过 $o$ 的不平行轴，利用同一列 $u_l$ 逼近，得共同型域相同。两份正权 $w,w'$ 均可比于 $|y-o|$，且 $w'/w$ 满足上节的速度比振荡条件，常数可依赖两组几何。故用上节的算子像估计将 $m_j$ 换成 $w'_j/(\tau+w)$ 的固定小倍，先送 $R\to\infty$，再以 (3) 送 $\tau\to0$，得第一对的共同算子域包含于第二对。交换即得相等。

加入法向算子 $A$ 后，固定 $\tau>0$，不同交点的 $\tau+w$ 仍互相可比，直接用同一速度比处理即可。因此存在**与中心无关**的共同算子域，包含所有有界正高度紧支预测，并且是每个 $L_\ell$ 和 $A$ 的算子核。这个结论只给上述共同域作为算子核，尚未说明更小的预测代数在每份图范数中稠密。
