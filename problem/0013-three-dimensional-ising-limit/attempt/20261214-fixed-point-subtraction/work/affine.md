# 剪切的远端荷与两次仿射变形的净通量

目标仍为题定临界自由态的 C。本页在任意一枚实际磁切线 $X$ 上工作。使用[分离插入][sep]、[点态][point]、[双镜首项][rank]、[任意平移 (1)][whole]、[两近窗 (1)][fusion]和[两槽接触 (2)][double]的欧氏部分。全部沿用各稿候选前提。特别，最后两项用到 07 [小度量配分][metric]，强于只知道分离应力及平移 Ward。不使用球反演，亦不在这里断言原格裸应力具有精确的逐点散度式。

## 1　结论

$T$ 按物理平移荷定标，$\Theta=\operatorname{tr}T$，$S=T-I\Theta/3$。写 $T_A=A:T$，$S_A=A:S$，$u\odot v=(uv^\top+vu^\top)/2$，$T_{uv}=T_{u\odot v}$。实对称无迹矩阵 $B$ 取 Frobenius 范数一。用 $\ell_B$ 记与 $B$ 同自旋的远端剪切荷，按
$$
            \ell_B(T_A(x))=B:A
$$
定标。它杀常数，同时平移全部插入值不变。下一节从实应力第三槽给出它的实现。下式 $d\Omega$ 为总质量 $4\pi$ 的角面积元。令
$$
 \begin{aligned}
   q(r)&=r^3\int \ell_B\big(T_{n,Bn}(rn)\,\Theta(0)\big)\,d\Omega(n),\\
   d(r)&=-r^3\int \ell_B\big(T_{nn}(rn)\,T_B(0)\big)\,d\Omega(n),\\
   p(r)&=-r^3\int \ell_B\big(S_{nn}(rn)\,S_B(0)\big)\,d\Omega(n).
 \end{aligned}
$$
三者有共同的绝对上界，且各自与 $B$ 无关。令点表示对 $\log r$ 求导。有精确公式
$$
 \boxed{\qquad d(r)+q(r)=3,\qquad
       \dot q(r)=r^3\int\ell_B\big(\Theta(rn) S_B(0)\big)\,d\Omega(n),
       \qquad p(r)=3-q(r)+\tfrac13\dot q(r).\qquad}                 \tag{1}
$$
特别地，哪怕没有任何伸缩固定端，也能只从三个无迹应力读出一份含迹的带方向响应，
$$
             q(r)=-3\int_1^\infty\frac{p(rt)-3}{t^4}\,dt .         \tag{2}
$$
在固定端 $\Theta$ 的分离插入全为零，$d=p=3$，$q=0$。这给出一个无需测量近距迹模板的固定点抵消。这里的 $q$ 与[两轴二点][axis]的反射平方不同。它来自**三点**，一枚应力置于无穷远。尚未取得 $q$ 的单侧符号。

## 2　实应力实现及接触项的极限

记 $P(n)$ 为绕 $n$ 的纯切向无迹正交投影，即[两轴稿][axis]的 $P_2$。取 $\eta\ge0$ 光滑、支在 $(1,2)$、不恒零，用分离测试
$$
              G_R=c_R R^6\int_1^2\eta(t)\int
                         T_{P(n)B}(Rt n)\,d\Omega\,dt .
$$
由旋转等变，$\int P(n)\,d\Omega=(8\pi/5)I$ 于无迹对称空间。取
$$
      c_R^{-1}=(8\pi/5) R^6\int_1^2\eta(t)q_2(Rt)\,dt\asymp1 ,
$$
其中 $q_2$ 为纯切向无迹二点本征值。于是 $\langle T_A(0)G_R\rangle=B:A$，且 $G_R$ 有二次范数 $O(R^3)$ 的壳代表。如需要严格等变的代表，连同 $B$ 一起作正交群平均即可。

先取 $B=(e_1\odot e_2)\sqrt2$。任意固定内读数 $V$ 与 $G_R$ 配对时自动只读[双镜首项 (1)][rank]的字符。故
$$
           \ell_B(V)=\lim_{R\to\infty}\langle V G_R\rangle,\qquad
           |\ell_B(V)|\le C s^3\|V\|_2\quad(V\text{ 在 }B_s).
                                                                    \tag{3}
$$
误差为 $O(s^3(s/R)^\delta\|V\|_2)$，因首项恰由上述配对归一。旋转和线性组合给一切 $B$。由[任意平移 (1)][whole]中超过三次的幂可平移固定内读数而不改变极限。分离点插入可先用各自小壳替代。因而
$$
      F_{ij,kl}(x-y)=\ell_B\big(T_{ij}(x)T_{kl}(y)\big),
      \qquad x\ne y
$$
实、偶、交换两槽不变，模至多 $C|x-y|^{-3}$。确实平移后取半径可比于 $|x-y|$ 的两份不交小壳，各付 $C|x-y|^{-3}$，随后用 (3)。正距光滑性可用[分离平移][move]于互离小球。任意紧的分离构型上均可先用 (3) 在稍大的共同球上作一致比较。

还要把两个近端的散度接触同时传给这个极限。不能用 (3) 假定重合的应力乘积已经是球内观测。以下用 $z=x-y$，$y$ 限制在固定紧集。

* 对有限 $R$，记 $A_R$ 为[两槽校准][double]在第三槽用 $G_R$ 所得的欧氏配分三阶导数，采用每槽度量变化 $2H$ 的约定。对每个固定 $R$，[两近窗 (1)][fusion]和相对坐标的分盒说明，$A_R$ 与从分离核扣零、一次 Taylor 所得延拓 $A_R^0$ 至多差 $\delta(z)$ 和一阶导的组合。系数先容许为 $y$ 的分布。此处只需对每个 $R$ 分别成立。
* 分离核在 $0<|z|<1/4$ 有**与 $R$ 无关**的界 $C |z|^{-6+2\alpha}$，其中 $2\alpha>1$。取两小壳相乘，扣去真空均值，在固定较大球外先用[翻号偶混合][even]，再配 $G_R$。后一步只付固定常数，由双镜首项从该大球传到 $R$，正好消去 $R^3$。大球上的预测可用开壳分隔放在稍大的球内。因此 $A_R^0$ 收敛为分布，所需的径向绝对积分在零处为 $\int_0^1 s^{-2+2\alpha}\,ds$。固定截断取关于 $z$ 偶，恒一于零附近。
* 第一槽散度在[两槽接触 (2)][double]中只读 $t_R(y)=\langle T(y)G_R\rangle$ 和它的一阶导数。$t_R\to B$ 局部一致，故散度收敛。$A_R-A_R^0$ 的散度也收敛。在上述零、一次对角项中，第一槽散度单射。常数项显然，一次项须同时在第一槽两指标对称、在导数和第一指标反对称，只能为零。取有限维线性左逆，由固定的 $z$ 测试分别取各阶系数，即得修正本身收敛。无需预设三阶配分导数关于远端的统一重合界。

所得延拓 $\mathcal A$ 满足两槽对称及两槽散度。第一槽的方程为
$$
 \partial_{z_i}\mathcal A_{ij,kl}
      =(\partial_{z_j}\delta)B_{kl}
       -\delta_{jk}(\partial_{z_i}\delta)B_{il}
       -\delta_{jl}(\partial_{z_i}\delta)B_{ik}.                   \tag{4}
$$
由上述唯一性，$\mathcal A$ 与 $y$ 无关，关于 $z$ 偶。因而它在同一 $z$ 上交换两对指标不变。也可在分离核极限后只扣零次项，偶性已消去一次项。对 $G_R$ 支撑超出某一欧氏时间半空间时，只用 [07 的欧氏度量 Ward][bridge]，或把远窗分成若干小片，每片另选时间轴。没有使用正质量实时间投影。

## 3　反对称化留下什么

取对称常矩阵 $M,C$ 和紧支速度 $v(z)=\chi(|z|)Mz$，$\chi=1$ 于原点附近。由 (4) 得
$$
      \mathcal A[e(v)\otimes C]
       =(\operatorname{tr} M)B:C-B:(MC+CM).
$$
把 $M,C$ 互换再相减。左边含 $\chi M\otimes C$ 的部分以**整个分布**交换相消，连同未知的零阶对角项。右边后两项也相消。令 $\chi$ 趋于半径 $r$ 的内球示性函数，只在正距读取导数，得
$$
 \begin{split}
  r^3\int \big[
       F(n\odot Cn,M;rn)-F(n\odot Mn,C;rn)\big]\,d\Omega(n)
       =(\operatorname{tr}M)B:C-(\operatorname{tr}C)B:M .
 \end{split}                                                       \tag{5}
$$
$F(A,C;z)=A_{ij}C_{kl}F_{ij,kl}(z)$。取 $M=I,C=B$ 即为 (1) 首式。三的归一来自体维数。推导中没有对径向生成元作谱假设。

(1) 第二式在正厚壳内对场 $x\mapsto Bx$ 作散度定理即得，另用分离核的交换。又 $p=d+\dot q/3$。三者有界由分离界，独立于 $B$ 由旋转等变的二次型和无迹对称表示不可约。解最后一式向无穷端积分即为 (2)。

## 4　对判别力的检查

若只保留 (4)、交换和分离量级，不能从该计算推出 $q=0$。举例说明一份**齐次解**。令 $L_{ij}(k)=\delta_{ij}-k_i k_j/|k|^2$，$k\ne0$。在三维 Fourier 侧把任意实倍数的
$$
      (B:\hat k\hat k^\top)L_{ij}(k)L_{kl}(k)
                                                                    \tag{6}
$$
加到 $\widehat{\mathcal A}$。它有两槽对称、偶性和零散度，分离核为 $O(|z|^{-3})$。更明确地，分离处的幂由零次齐次性和离零光滑性得到，可把频率切成二幂环逐片积分。以 $\widehat\delta=1$ 为约定，这一增量对 $q$ 的贡献恰为 $-4/15$。确实把第一槽与 $e(\chi Bz)$ 配对，第二槽取 $I$。散度为零，故 $q$ 的增量恰是延拓的 $B,I$ 槽对径向 $\chi$ 的值。由齐次性及 $\chi(0)=1$，该值为 Fourier 符号的球面平均，即 $-2\,\mathbb E(B:\hat k\hat k^\top)^2=-4/15$。

还可以保持整个双迹槽不动。令 $M=LBL-(B:L)L/2$，改加 $L\otimes M+M\otimes L$。此时 $q$ 的增量为 $2\mathbb E|M|^2=4/5$，因为 $M$ 为 $B$ 的秩二正交投影，平均投影是五维无迹空间上的 $2/5$ 倍恒等。两个反测只在三点的线性约束中使用，未宣称来自磁场或正的测度。单凭 (1) 不能把 $q$ 认成净正耗散，也不能把 $q=0$ 认成已足够 C。

[sep]: ../../20261211-conformal-locality/stress/separated.md
[point]: ../../20261211-conformal-locality/local/point.md
[move]: ../../20261211-conformal-locality/local/translation.md
[rank]: ../../20261211-scale-rigidity/mirror/stress.md
[whole]: ../../20261213-bridge-entropy/work/whole.md
[axis]: ../../20261212-ising-trace-ward/axis.md
[even]: ../../20261211-conformal-locality/field/base.md
[fusion]: ../../20261211-ising-c4-07-radial-comparison/chart/fusion.md
[metric]: ../../20261211-ising-c4-07-radial-comparison/chart/partition.md
[double]: ../../20261211-ising-c4-07-radial-comparison/metric/double.md
[bridge]: ../../20261211-ising-c4-07-radial-comparison/chart/bridge.md
