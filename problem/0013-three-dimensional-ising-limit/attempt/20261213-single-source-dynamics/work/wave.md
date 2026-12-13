# 双迹为零时单应力的边界型与缺陷谱

## 结论和前提

固定题定模型的一枚实际磁切线 $X$。假设真实应力迹 $\Theta\ne0$，双迹远端核 $G_X\equiv0$。这包括结果库 `zero-double-trace-branch-remains` 与 `zero-trace-table-separated-recurrence` 所得零谱反例分支中的非固定切线，以下无需平均。

采用下列候选结果及各自的上游条件。

* 02 [有界迹子网 (1)](../../20261211-ising-c4-02-entropy/beam/algebra.md)，即 `trace-algebra-light-shell-vanishing`。全偶 Hilbert 空间上真空 $\Omega$ 对任意开菱形的迹子网 $\mathcal N(O)$ 循环分离。记 $F$ 为全偶光壳首项，则 $F_A=0$ 对 $A\in\mathcal N(O)$ 成立。对有限迹酉词的线性组合 $A,B$ 和一枚光滑紧支应力窗 $T$，
  $$
                 F_{A^*TB}=F_T\,\langle A\Omega,B\Omega\rangle .
                 \tag{1}
  $$
* 02 [全物理动量首项 (1)](../../20261211-ising-c4-02-entropy/beam/shear.md)及[应力方向 (1)](../../20261211-ising-c4-02-entropy/track/quotient.md)。在固定大盒内，首项的光锥二次范数受真空两腿普通范数之和控制，对平移按自由波相位变换。使用其两腿图闭包版本。
* 08 [局域应力 (1)–(4)](../../20261211-ising-c4-08-even-spectrum/operator.md)以及 t16w [局部推进 (3)](../../20261211-conformal-locality/ray/boost.md)。前者的能量估计对单位转换后的实际切线共同成立，后者在内平台上对局域应力窗也实现真正的 Lorentz 推进。

下面构造一个局部光壳读数 $\ell$，以及与 $\mathcal N(O)$ 中所有酉对易的闭对称算子 $Z$。它在迹子网真空域上与每枚实应力窗有标量形式交换子。若可将这个关系直接迭代到两枚应力，就会与局部推进矛盾。实际计算给出以下更精确的结果。

1. $Z^*$ 在单应力波上的 Green 边界型恰好是双应力乘积的光壳读数。任意多互类空小盒中的局部推进荷和 $T_{vv}$ 窗给出任意高秩的反对称部。特别 $Z$ 的两个缺陷指标均无穷，任何对称延拓都不能纳入这整组单应力波。
2. 将各尺度单应力波投向缺陷空间，得到下文 (10) 的正迹类算子。归一后的特征值满足 $\lambda_j\gtrsim j^{-5/2}(1+\log j)^{-9/4}$。其 $0<\alpha\le2/5$ 阶 Rényi 熵全部无穷，但 von Neumann 熵有限。

第二条说的是一份显式的向量混合谱。它没有被认同为真空的约化态或两区域的互信息。结论与已知的局域互信息有限性相容，未排除零谱分支。

## 一份可磨光的局部代表

内积对第二变量线性。取嵌套的开菱形 $O\Subset O_1\Subset O_2$，三者均以原点为中心。先在 $O_2$ 内取
$$
 \ell_0(C)=\langle h,F_C\rangle+
                       \overline{\langle h,F_{C^*}\rangle},
$$
其中 $h$ 为正光锥上光滑紧支的波，远离锥顶。$\ell_0$ 是复线性泛函，$\ell_0(C^*)=\overline{\ell_0(C)}$。两腿界给出 $x_0$ 使
$$
       \ell_0(C)=\langle x_0,C\Omega\rangle+
                         \langle C^*\Omega,x_0\rangle .
                                                        \tag{2}
$$
确实，先对自伴元的真空腿用实 Hilbert 空间的 Riesz 表示，取表示向量的一半，再复线性延拓。这一证明对两腿图闭包相同。所用应力乘积属于该闭包。具体地，实应力窗本质自伴且酉保全部能量图，见有界迹子网稿 (2) 及其后。用 $\sin(\epsilon T)/\epsilon$ 逼近一个实窗，在任一固定光滑向量的每一能量图内收敛，从高若干阶图到指定图的范数一致有界，均由酉的积分式及应力图界得到。故任意固定有限乘积与反序乘积可同时逼近。插入有限迹酉词也一样。

令 $D$ 为总能量，$U(t)=e^{itD}$。以原点附近实偶非负的光滑时间窗 $\beta$ 作平均，$\int\beta=1$，支足够小使 $O_1$ 的这些平移均在 $O_2$。置
$$
 \ell(C)=\int\beta(t)\ell_0(U(t)CU(-t))\,dt,\qquad
 x=\int\beta(t)U(-t)x_0\,dt .
$$
则 $x\in\mathcal D_\infty=\bigcap_m\mathrm{Dom}(1+D)^m$，(2) 在 $O_1$ 上换成 $\ell,x$ 成立。光壳上只将 $h$ 乘了一枚在其支撑上可取严格正的实 Fourier 窗。特别对有限迹酉词的线性组合有
$$
       \ell(A)=0,\qquad
       \ell(A^*TB)=\ell(T)\,\langle A\Omega,B\Omega\rangle .
                                                        \tag{3}
$$
第一式对整个 $\mathcal N(O)$ 成立。第二式对一般复应力窗用线性延拓。

可选 $h$ 使分布 $m(z)=\ell(T_{vv}(z))$ 是原点附近时间导数非零的实光滑函数。说明这一点。正光锥坐标记作 $(s,p)$，$s=|p|$，$b$ 为与 $v$ 配对的动量。按所引应力方向及全动量稿，$T_{vv}(f)$ 的首项为固定非零常数乘 $b^2\widehat f(s,p)$。也可直接在避开 $b=0$ 的紧锥片上读这个等式。在固定轴适配标架，真空腿为 $b^2 U$ 乘该窗在真实质量壳的变换，$U=J_t1+J_\ell1/2$。转到沿 $p$ 的标架，两轴静止系夹角按全动量稿的小角公式为 $O(M)$，仅有自旋零和二，光壳上的系数由首项唯一性给出。故可在这样的片上取非负非零窗，再乘常数相位使配对取正弦分量。因频率紧支，(2) 确定的实读数在点位置上平滑，关于 $z\mapsto-z$ 为奇函数，在原点的时间导数非零。

还可使 $x$ 对时空反演为奇。这里直接在 08 局域应力稿 (3) 的实面表示中取复共轭再合成空间绕原点旋转 $\pi$，记所得反酉为 $J_0$。它固定真空且 $J_0^2=1$。面转移由实条件均值给出，故复共轭保 $D$，把实时间平移换成相反平移。该稿 (3) 中欧氏实张量的 Wick 因子在共轭下每个时间指标给一次负号，空间旋转每个空间指标再给一次负号。于是
$$
           J_0 T_{\mu\nu}(z)J_0=T_{\mu\nu}(-z)
$$
按涂抹分布成立。迹酉词在此变换下仍是迹酉词，中心菱形的迹代数不变。以 $(x-J_0 x)/2$ 替代 $x$，相应将读数替代为
$$
        \tfrac12\big(\ell(C)-\overline{\ell(J_0 C J_0)}\big).
$$
这样 (2)–(3) 仍成立，$m$ 不变，并有 $J_0x=-x$。以下使用这一选择，在 $O$ 内取一片 $m\ge c>0$ 的开区，可将开区中心取在任一合适的小非零时间 $t_*$。

## 缺陷空间上的双应力公式

在 $\mathcal N(O)\Omega$ 上定义
$$
                     Z_0(A\Omega)=iAx .
$$
分离性给良定义，循环性给稠密性。由 $\ell(A^*B)=0$ 可知 $Z_0$ 对称。记 $Z=\overline{Z_0}$，则 $Z$ 与 $\mathcal N(O)$ 的每个酉在图意义下对易。有限迹酉词的线性组合给出图核，因为在 $\mathcal N(O)$ 内作有界强逼近时可同时作用在 $\Omega,x$ 上。

对实应力窗 $T$ 和有限迹酉词线性组合 $B$，(3) 给
$$
     T B\Omega\in\mathrm{Dom}\,Z^*,\qquad
     Z^* T B\Omega=iTBx-i\ell(T)B\Omega .                \tag{4}
$$
事实上与 $A\Omega$ 配对时，$\langle Z_0 A\Omega,TB\Omega\rangle=-i\langle x,A^*TB\Omega\rangle$，再用 (2)–(3) 即得右端。这里 $Bx$ 光滑，图核已足够。式 (4) 只把输出放在伴随域。

写
$$
       \mathfrak b(u,v)=
       \frac{\langle u,Z^*v\rangle-\langle Z^*u,v\rangle}{i}.
$$
对实应力窗 $P,T$，设 $\omega(C)=\langle\Omega,C\Omega\rangle$。由 (4) 在两个槽分别计算得到
$$
 \begin{aligned}
  \mathfrak b(PA\Omega,TB\Omega)
   ={}&\ell(A^*P T B)\\
      &-\ell(T)\omega(A^*P B)-\ell(P)\omega(A^*T B).
 \end{aligned}                                                     \tag{5}
$$
特别当 $P,T$ 均已扣去真空期望，取 $A=B=1$，右边恰为 $\ell(PT)$。减去真空常数对边界型无影响，且无论是否扣除，均有
$$
           \mathfrak b(P\Omega,T\Omega)-
           \mathfrak b(T\Omega,P\Omega)=\ell([P,T]).            \tag{6}
$$
未让 $Z^*$ 作用于双应力波。

为明确谱量，设 $\mathcal E_\pm=\ker(Z^*\mp i)$。在 $Z^*$ 的图内积下有正交分解
$$
  \mathrm{Dom}\,Z^*
   =\mathrm{Dom}\,Z\oplus\mathcal E_+\oplus\mathcal E_- .
$$
确实与 $\mathrm{Dom}\, Z$ 图正交的 $u$ 满足 $Z^*u\in\mathrm{Dom}\,Z^*$ 且 $(Z^*)^2u=-u$，可分解为两个特征向量，逆向与正交性由定义即得。将 $u$ 的两份缺陷分量 $u_\pm$ 视为普通 Hilbert 向量，令 $\Gamma u=\sqrt2(u_+,u_-)$，$J=\mathrm{diag}(1,-1)$。直接代入得到
$$
        \mathfrak b(u,v)=\langle\Gamma u,J\Gamma v\rangle,
        \qquad \|\Gamma u\|\le\|u\|_{\mathrm{Dom}\,Z^*}.
                                                                  \tag{7}
$$

## 在同一片上同时取得许多独立方向

取 $r=2^{-n}$ 足够小，在 $m\ge c$ 区域的 $t=t_*$ 平面内选 $N_n\asymp r^{-2}$ 个中心 $z_j=(t_*,x_j,y_j)$，以充分大固定倍的 $r$ 为间距。以 $w=r$，在每个中心平移局部推进稿的 $K$，其横窗取 $g((y-y_j)/r)$，$g$ 为固定的大平台。记所得实窗为 $P_j$。每枚支撑半径至多 $C r$，故不同组可保证严格类空。固定一枚非负非零光滑紧窗 $f$，支撑足够靠近原点，取
$$
       T_j=\int f((z-z_j)/r) T_{vv}(z)\,d^3z .
$$
这里没有乘 $r^{-3}$。按局部推进稿 (3)，$T_j$ 在平台内部，$P_j$ 对它实现以 $z_j$ 为原点的真实纵向推进。在 $s=0$ 求右导数，$i[P_j,T_j]$ 为该张量窗的无穷小推进，整体符号随作用方向而定。两槽在光滑域上均可微，因而这个恒等式对真空腿及其伴随腿成立。推进使 $v$ 伸长 $e^s$，两次 $v$ 指标给权的绝对值二。轨道项是以 $z_j$ 为中心的一次线性向量场。故
$$
 \begin{split}
   |\ell([P_j,T_j])|
      &= r^3\left|\,\pm2 m(z_j)\int f+O(r)\right|
          \ge c_1 r^3,\\
   [P_j,T_k]&=0\quad(j\ne k).
 \end{split}                                                       \tag{8}
$$
第一式可先把几何推进后的窗直接配 $m$，对推进参数求导，位置微分只付 $C r\sup|\nabla m|$。第二式按局部从属和共同光滑域读。不同组的 $P$ 之间、$T$ 之间也同样对易。

把 $P_1\Omega,T_1\Omega,\ldots,P_{N_n}\Omega,T_{N_n}\Omega$ 依次记作 $u_{n,k}$。以 $\Gamma u_{n,k}$ 为列组成 $L_n:\mathbb C^{2N_n}\to\mathcal E_+\oplus\mathcal E_-$。令 $H_n=L_n^* J L_n$。由 (6)–(8)，$H_n-H_n^{\mathsf T}$ 是 $N_n$ 个二阶反对称块的直和，全部奇异值至少 $c_1 r^3$。这里确实取转置。

令 $k_n=\lfloor N_n/3\rfloor+1$。将 $L_n$ 截断到前 $k_n-1$ 个奇异方向得 $L^0$，令 $R=L_n-L^0$。则
$$
  H_n-R^* J R=(L^0)^*J L_n+R^* J L^0
$$
的秩至多 $2(k_n-1)$。由于 $4(k_n-1)<2N_n$，上述低秩部分的反对称化有非零核，而 $R^*JR$ 的反对称化范数至多 $2\|R\|^2$。这证明
$$
                 s_{k_n}(L_n)^2\ge c_1 r^3/2 .                  \tag{9}
$$
特别总缺陷维数无穷。又 $J_0 Z_0 J_0=Z_0$，这由 $J_0 x=-x$ 及 $J_0 i J_0=-i$ 直接得到。故 $J_0$ 保闭包及伴随，交换两个缺陷空间。两个指标都无穷。若一次性把所有这些波放入某个对称延拓域，边界型在其上应为零，与 (8) 矛盾。

## 缺陷谱与熵

每列的范数有与 $n,k$ 无关的上盖。事实上 $P_j$ 中的时间平均给 $r^{-1}$，推进坐标给 $r$，所以 $P_j,T_j$ 都是固定形状无幅度因子的窗。对任一这样的窗 $C_j$，08 局域应力 (1) 在长度单位 $r$ 中给
$$
                   \|C_j u\|\le C\|(1+rD)^3u\|.
$$
这用真实应力三次量纲抵去时空体积，换单位后的切线可以不同。也可把该稿 (3)–(4) 的能带宽度换成 $r^{-1}$，分块估计多付 $r^{-3}$ 恰由窗体积抵去。对 $u=\Omega,x$ 应用，再用 (2)、(4)、(7) 即得列上盖。

在外直和缺陷空间中构造
$$
       a_n=n^{-9/4},\qquad R_* =\sum_{n\ge n_0}\frac{a_n}{N_n}\,L_n L_n^*,
       \qquad \rho=R_*/\operatorname{Tr}R_* .                 \tag{10}
$$
这里 $n_0\ge1$ 足够大。列上盖保证正级数迹范数收敛，(9) 保证总迹非零。特征值按降序带重数，单层下盖及极小极大原理给
$$
       \lambda_{k_n}(\rho)\ge c n^{-9/4} 2^{-5n}.
$$
给定大 $j$，取 $n$ 使 $2^{2n}$ 是足够大固定倍的 $j$ 且仍与 $j$ 可比，便得
$$
      \boxed{\quad \lambda_j(\rho)
                 \ge c j^{-5/2}(1+\log j)^{-9/4}.\quad}         \tag{11}
$$
故 $\operatorname{Tr}\rho^\alpha=\infty$ 对 $0<\alpha\le 2/5$ 成立，端点用 $\sum j^{-1}(1+\log j)^{-9/10}=\infty$。

另一方面，von Neumann 熵 $S(\rho)$ 有限。将每列归一为纯态，混合权为
$$
        p_{n,k}=\frac{a_n\|\Gamma u_{n,k}\|^2}
                    {N_n\operatorname{Tr} R_*}
$$
（零列略去），层质量 $p_n\le C a_n$。各层至多 $2N_n$ 个标签，故
$$
 -\sum_{n,k}p_{n,k}\log p_{n,k}\le
       -\sum_n p_n\log p_n+\sum_n p_n\log(2N_n)<\infty .
$$
此经典熵上盖 $S(\rho)$。确实把各列乘权平方根作 Hilbert–Schmidt 合成算子，反序平方的非零特征值与 $\rho$ 相同，对角恰为 $p_{n,k}$。对 $-s\log s$ 的凹性逐个对角元使用再求和即可。

## 对唯一性的含义

在形式层面，(4) 容易使人期待光壳读数来自一个对所有应力窗作标量位移的生成元。若可以对第二枚应力再次使用这个关系，便会错误地得到 $\ell([P,T])=0$。这里 (5) 确定了失败项，(8)–(9) 说明失败项在任意小开片上都不能由有限个例外方向承担。只要能在反例切线上给出使这些列全部落入同一对称延拓的独立估计，即可排除本分支。另一种充分条件是 (10) 的缺陷混合在临界阶有有限 Rényi 熵。

结果库 `poincare-diamond-net` 的面积型上盖控制有间隙局域代数及外部交换子间的真空互信息。这里 $Z$ 的缺陷投影在迹子网的交换子中，未得到其在相隔正距的物理外部区域中的定位。(10) 还是主动选择的一族单应力波的混合。即便对此混合直接给出 von Neumann 熵有限，也已经与 (11) 同时成立。因而需要一个能控制缺陷投影或更高谱尾的额外输入。这个论证既未排除 $G_X\equiv0$，也没有处理正双迹谱分支。
