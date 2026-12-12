# 穿过薄方环的两次受控交换

Lacia，与 03 并行得到先锐交换再修复的办法。下文给出本端具体实现。输入是题定模型的两份独立原格样本，使用 t16v [任意外场的条件赔率 (3)][odds]、[面片的两项条件比较][piece]，保留这些输入的候选状态。以空间片迹的零时面为格面，格距 $h\downarrow0$，长度都用已换元的单位。两份样本只读格面，其联合律记作 $p$。用计数测度波函数时真空为 $\sqrt p$。无限面时所有改变支撑有界，先给定一大方块外的整份记录，在内部使用条件概率及计数测度。外层按其边际积分。下文给出的门在内侧只读有限区域，因而不要求为整个无限面取计数测度。

## 一致条件比较

固定 $\alpha>1/2$ 为面片稿的臂指数，$\nu=\alpha-1/2>0$。若要补的一条带 $E$ 可用 $q$ 个直径 $O(s)$ 的格盒覆盖，$h\le s$，两次条件下只在距它至少 $d$ 的资料上有区别，其他给定的站及自旋值相同，$s\ll d$，则两份条件律满足
$$
  \|\sqrt{p_1(E)}-\sqrt{p_2(E)}\|_{\ell^2}
                  \le C\sqrt q\,(s/d)^\alpha .                       \tag{1}
$$
远处可以是不同值，也可在一边不读而另一边读取。把带分成不重复的小块，给定共同资料和同一份已揭示的小块取值后，当前块在两种远端下的对数密度差至多 $C(s/d)^\alpha$。这是任意图样赔率对指定端点取值的比较，不需要这些图样在共同耦合下常见。每步的 Hellinger 距离平方至多 $C(s/d)^{2\alpha}$。按顺序相乘的两份律，其平方根内积至少是各步统一内积下界的乘积，从而得 (1)。同样适用于两副本或其合并后逐格披露。以后 $\delta$ 固定先送 $h\downarrow0$，$O(\delta)$ 宽的有限长带在固定正距比较时费用 $O(\delta^\nu)$。

## 切口

取 $R\ge10$，在平面上记
$$
 \begin{split}
  U&=\{\|(x,y)\|_\infty<1\},\\
  M&=\{1\le\|(x,y)\|_\infty<1+\delta\},\qquad
  V=\{\|(x,y)\|_\infty\ge1+\delta\}.
 \end{split}
$$
边界点取一侧即可。$0<\delta<10^{-4}$，$u,m,v$ 为三块在两副本中的记录，此处 $u,v$ 暂不表示光坐标。以折线把 $U$ 切成左、右两块，
$$
 \begin{split}
   U_-&=U\cap\{x<\kappa(y)\},\quad U_+=U\setminus U_-,\\
   \kappa(y)&=\begin{cases}
       1/(4R^2),&|y|<1/2,\\
       1/100,&|y|\ge1/2 .
      \end{cases}
 \end{split}                                                        \tag{2}
$$
折线 $\Gamma$ 包含两条横接段以及与 $\partial U$ 的交点。令 $s_\pm$ 对换 $U_\pm$ 两副本，$s=s_-s_+$，均只作用于 $u$。

定义两个允许区域的格门 $T_\pm$，各自的第一个操作是计数测度下的置换 $s_\pm$。第二个操作的作用域及控制域如下。取 $\ell=10^{-3}$，
$$
 \begin{split}
   I_\pm&=\{p\in M:\operatorname{dist}_\infty(p,U_\pm)<2\ell\},\\
   J_\pm&=\{p\notin I_\pm:
                         \operatorname{dist}_\infty(p,I_\pm)<\ell\}.
 \end{split}
$$
第二个操作只转动 $I_\pm$，只以 $J_\pm$ 作控制。两份 $I_\pm$ 允许重叠。$T_\pm$ 的总支撑在 $U_\pm\cup I_\pm\cup J_\pm$。可取支撑的紧包络，在 $(2)$ 连接处保留依赖 $R$ 的小余量，其余门的常数不依赖 $R$。

## 一步操作

对 $r\in\{1,s_-,s_+,s\}$ 写
$$
       \Psi_r[F](u,m,v)
         = F(ru,v)\sqrt{p(ru,v)}\sqrt{p(m\mid u,v)} .               \tag{3}
$$
无穷外端用前述条件读法。$F$ 可为复值，$\|\Psi_r[F]\|=\|F\|_{L^2(p_{U,V})}$。$F=1$ 只写 $\Psi_r$。同一门对任意 $F$ 及 $r$ 满足
$$
 \boxed{\qquad
        \|T_\pm\Psi_r[F]-\Psi_{r s_\pm}[F]\|
                     \le C\delta^\nu\|F\| .
       \qquad}                                                       \tag{4}
$$
常数对充分细格一致，亦不读 $F$ 的秩或上确界。

确实置 $I=I_\pm$，$J=J_\pm$，$K=M\setminus I$。第一步置换后，(3) 的前两个因子已正确，最后一个变成 $\sqrt{p(m\mid s_\pm u,v)}$。$K$ 距改变的 $U_\pm$ 至少 $2\ell$。由 (1)，$K$ 的条件边际平方根换成 $\sqrt{p(K\mid u,v)}$ 的费用至多 $C\delta^\nu$。对 $I$ 的条件，先给定 $K$。输入、目标两份条件概率的平方根均可分别换成只给 $J$ 的平方根，费用也至多 $C\delta^\nu$。按置换后的坐标，所用的两份 $J$ 记录就是在 $J\cap U_\pm$ 互换和不互换的两张表。对每份控制表取将第一根单位向量送到第二根的实正交矩阵，例如相同时取恒等，其余用沿两者之差的反射。按表作块对角直和，就是第二个操作。它是酉，故撤去近似费用不放大。以上误差对每个 $(u,v)$ 一致，把前两个因子的模平方积回即得 (4)。

于是按任一顺序
$$
     \|T_+T_-\Psi_1[F]-\Psi_s[F]\|
              +\|T_-T_+\Psi_1[F]-\Psi_s[F]\|
                                \le C\delta^\nu\|F\| .                \tag{5}
$$
这里 $\Psi_s$ 通常不接近真空，不用它与真空的标量重合。

## 最后的密度

令 $K(u,v)=p(u,v)/(p(u)p(v))$，由两副本的独立性，它是两枚单副本密度的积。于是
$$
          \Psi_s[F]=F(su,v)\,D(u,v)\Omega,\qquad
             D=\sqrt{K(su,v)/K(u,v)} .                              \tag{6}
$$
$\|D\Omega\|=1$。对固定 $\delta$，$D$ 有依赖 $\delta$ 的双向界。按 t16v [分离核 (3)][projection]及 07 [核的跨切线使用][kernel]，在原格到实际切线、以及实际切线间的共同逼近下，$D\Omega$ 都强收敛。先在 $U,V$ 的独立边际积上取极限，在此参考测度上 $s$ 是保测变换，最后用双向上盖换回真实联合律。$D$ 不需要在 $\delta\downarrow0$ 时有一致上盖。$F$ 若是在某一项实际切线上给定的二次可积函数，可用有界连续柱函数作强逼近，(3) 的等距给出 (6) 的同一极限。此处只用整块交换，**没有**对 $s_\pm$ 使用这一强收敛。

只作第一门后的 $\Psi_{s_\pm}$ 要在折线附近另取支撑，见[缝的修复](slit.md)。两份门与实时间算子的衔接见[过格](pass.md)。

[odds]: ../../20261211-tangent-uniqueness/box/posterior.md
[piece]: ../../20261211-tangent-uniqueness/fk/subplane.md
[projection]: ../../20261211-tangent-uniqueness/fk/projection.md
[kernel]: ../../20261211-ising-c4-07-radial-comparison/massless/kernel.md
