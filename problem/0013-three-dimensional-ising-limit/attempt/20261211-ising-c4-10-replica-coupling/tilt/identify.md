# 一次对数积分决定完整磁场

ising-c4-10 内部 tilt。固定三维最近邻单位耦合、零场、精确临界无限体积自由态，两条实际磁切线 $X,Y$ 可以各自乘任意固定正常数。这里 $X,Y$ 也指它们在同一平面上的迹。采用[单面稿](../plane/charge.md)的候选输入及记号，另用 t13w 的[两团修正 (2)](../../20261211-scale-rigidity/response/cubic.md)、[多盒稿 (1)–(4)](../../20261211-scale-rigidity/response/addition.md)和 t13s 的[多团上盖 (1)](../../20261211-tangent-uniqueness/field/cluster.md)。本稿不假设任何尺度律。

## 读数

对光滑紧支非负面窗 $f$ 记 $I_f=\int f$，$q_{X,f}(t)=L_X(t f)$。定义
$$
 F_X(f)=\int_0^\infty
       \left(t I_f\mathbf 1_{\{t<1\}}-q_{X,f}(t)\right)\frac{dt}{t^2}.
                                                                    \tag{1}
$$
这里 $q_{X,f}(t)=t I_f+O_f(t^3)$ 于零，且 $0\le q_{X,f}(t)\le C_{\operatorname{supp} f,X}$ 在正轴上成立。分别用翻号、指数矩、远端磁荷对一次范数的有界性和 FKG。故 (1) 绝对收敛，$F_X(0)=0$。换元给
$$
      F_{cX}(f)=F_X(f)+I_f\log c,\qquad
      F_X(c f)=c F_X(f)+c I_f\log c\qquad(c>0).
                                                                    \tag{2}
$$
这也可以看作[射线密度 (1)](ray.md)的对数矩，
$$
     F_X(f)=\tfrac12\int_0^\infty(\log u+\gamma_{\rm E})p_f(u)\,du .
$$
对数可积性在无穷远由指数尾保证，零点可由 $Q_f(v)=O_f(v^{-1/2})$ 得 $P_f(u)=O_f(\sqrt u)$。把 (1) 在 $t=1$ 分开，两边各为定号积分，按 (1) 的 Laplace 表示换序，常数由 $\int_0^\infty(\mathbf1_{v<1}-e^{-v})dv/v=\gamma_{\rm E}$ 给出。后文只需定义 (1)。

**定理。** 以下等价。

1. 对每一对非负面窗 $f,g$，$F_X(f+g)-F_X(f)-F_X(g)$ 与 $Y$ 的对应差相同。
2. 有常数 $c>0$ 使 $F_X(f)=F_Y(f)+I_f\log c$ 对全部非负面窗成立。
3. 三维体场满足 $X_{\rm bulk}\overset{\rm law}=cY_{\rm bulk}$，其中 $c$ 与第二项相同。

后两项依次推出前项立刻见 (2)。第一项只须对支撑充分远隔的两窗作检验，距离下限可依赖各自的未平移形状。

## 远隔两份窗

写 $\tau_R g(z)=g(z-R e_1)$，$K_X(R)$ 为平面二点密度。对非零 $f,g$ 有
$$
 \begin{aligned}
 \lim_{R\to\infty}
  \frac{F_X(f+\tau_R g)-F_X(f)-F_X(g)}{K_X(R)}
   &=J_X(f,g),\\
 J_X(f,g)&=\int_0^\infty q_{X,f}(t)q_{X,g}(t)
               [q_{X,f}(t)+q_{X,g}(t)]\frac{dt}{t^2}\in(0,\infty).
 \end{aligned}                                                       \tag{3}
$$
证明在任一固定 $t>0$ 应用两团修正 (2)，得到被积函数的极限。该稿虽取体窗，其原格证明对当前平面窗完全相同。具体地，两份各自均值一的指数权是任意局部非负读数，支撑仍在固定盒内，投到距离相当于 $R$ 的两张格面后，分母的首个修正为 $K_X(R)q_{X,f}(t)q_{X,g}(t)$。分子除两份单独磁荷之外只有一奇一中心化偶项，用[多盒稿 (1)](../../20261211-scale-rigidity/response/addition.md#输入和单位)中的热上界 $P\lesssim d^2 R^{-\zeta}$ 与磁上界 $d$，在大盒用磁泛函归一后为 $O(P)=o(K_X(R))$。这是两团修正稿中相同的单位换算。各盒读数与磁荷在固定物理距离、固定 $t$ 下由平面迹及远端逼近传递。

为交换强度积分，用[多团稿 (1)](../../20261211-tangent-uniqueness/field/cluster.md)取两团且最小式中 $w_i=a_i$。原格中 $a_i$ 为真实磁荷，除格胞场乘子 $u_n$ 后趋于相应的 $q_{X,f}(t)$ 或 $q_{X,g}(t)$。真实二点乘 $u_n^2$ 传给 $K_X(R)$。支撑盒半径固定而 $R$ 充分大，故
$$
   0\le q_{X,f}(t)+q_{X,g}(t)-q_{X,f+\tau_R g}(t)
        \le C K_X(R)\min(t,1)^3 .
$$
这里用 $q_{X,f}(t)\le t I_f$ 及固定盒磁荷上盖。右端除 $K_X(R)t^2$ 后可积。严格正性只需零附近的一次展开。这给 (3)。

若定理第一项成立，固定一对非零窗，由 (3) 得
$$
   \frac{K_Y(R)}{K_X(R)}\longrightarrow k>0,\qquad
                    J_X(f,g)=k J_Y(f,g)                             \tag{4}
$$
对所有非负面窗对成立。常数 $k$ 不依赖窗。

## 拆开三项的乘积

在 $J(f,g)$ 中以 $f+\tau_L h$ 代 $f$。$L\to\infty$ 时磁荷趋于两个单独磁荷之和，由 (3) 证明的点态修正即可。非负源下 GHS 给所有 $L$ 上的次可加上盖，仍能通过 $t$ 积分。减去 $J(f,g)+J(h,g)$ 后，恰留下
$$
                 2\int_0^\infty q_f(t)q_h(t)q_g(t)\frac{dt}{t^2}.
$$
因此 (4) 对这个三线性乘积也成立。这里的三线性是对三条函数曲线 $q_f,q_h,q_g$ 而言。每次先在 (3) 送最远的距离 $R$ 到无穷，再在已经对任意固定窗成立的 (4) 中送 $L$ 到无穷。无需两个距离的联合误差。

定义
$$
        A_{X,f}(z)=\int_0^\infty q_{X,f}(t)t^{-1-z}\,dt
                         \qquad(0<\Re z<1).
$$
它在条带内全纯，实 $z\in(0,1)$ 时为正。令 $a,b,c>0$ 且 $a+b+c=1$。分别以 $x f,y h$ 代 $f,h$，把三线性乘积对 $x^{-1-a}y^{-1-b}dx\,dy$ 积分，Tonelli 和换元给
$$
        A_{X,f}(a) A_{X,h}(b) A_{X,g}(c)
             = k A_{Y,f}(a) A_{Y,h}(b) A_{Y,g}(c) .                  \tag{5}
$$
故 $A_{X,f}(a)/A_{Y,f}(a)=r(a)$ 与窗无关。$\log r$ 光滑，三项之和只看总和一。固定 $c$ 作一次求导，得 $(\log r)'(a)=(\log r)'(b)$ 只须 $a+b<1$。借一枚足够小的中间点可比较任意 $a,b$，故 $\log r$ 是仿射函数。由
$$
            \lim_{a\uparrow1}(1-a) A_{X,f}(a)=I_f
$$
及 $Y$ 的同一式，得到某个 $d>0$ 使 $r(a)=d^{a-1}$，并由 (5) 有 $k=d^{-2}$。

两边全纯延拓到条带后，固定实部，换 $t=e^s$，由可积函数的 Fourier 唯一性给 $q_{X,f}(t)=d^{-1} q_{Y,f}(d t)$。因此全部非负面窗上的磁荷与 $dY$ 相同。用正组合极化及[单面稿 (4)](../plane/charge.md#不在面内用平方的二次自平均)恢复平面迹和体场律。再回到 (2)，证明定理，且 $c=d$。

## 应用范围

若对全部方差一实际切线证明 (3) 分子对每个固定 $f,g,R$ 一致，则由定理和标准差归一得到同律，再接[换单位论证](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)得到 C。若只在同一切线上比较其自身的两种伸缩，仍只给该切线的尺度律。两种范围都未证明一致性。
