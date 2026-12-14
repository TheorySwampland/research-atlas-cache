# 加速双曲面上的磁场限制，能量图与局域从属

采用[时样面第 1 节](ikwedge.md)、[非固定端第 4 节](ikdensity.md)所用的零时点型估计、[真实时间能量稿][e]和各自的候选输入。这里**只用能量界和协变性**，不假设固定端、访问频率、平面重构或类时面循环性。任取实际体切线，记磁 Hilbert 空间为 $\mathcal H$，真空 $\Omega$，体磁网 $\mathcal W$，物理能量 $H$，空间动量 $P_x,P_z$，$H\ge\sqrt{P_x^2+P_z^2}$。实时间坐标 $(t,x,z)$，右楔 $W=\{x>|t|\}$。

## 1　限制与所用代数

取任意 $R>0$。在加速面
$$
          q_R(s,z)=(R\sinh s,R\cosh s,z)
$$
上，对任意 $f\in C_c^\infty(\mathbb R^2)$，定义
$$
                A_R(f)=\int f(s,z)\phi(q_R(s,z))\,ds\,dz .          \tag{1}
$$
测试可限制于任意非空开区，包括 $s\in\mathbb R,\ z\in I$ 中任意小开段 $I$。未乘诱导面元的常数 $R$。对 $N=1+H$，$\mathcal D_\infty=\bigcap_{j\ge0}\operatorname{Dom} N^j$，有
$$
  \boxed{\quad\|N^j A_R(f)\psi\|\le C_{j,f,R}\|N^{j+4}\psi\|,
       \qquad j=0,1,\ldots,\quad\psi\in\mathcal D_\infty .\quad}   \tag{2}
$$
常数在指定紧支撑上只用有限个测试半范数。允许 $R$ 在任意正紧带中变化。$(1)$ 给 $\mathcal D_\infty$ 到自身的连续算子，实窗时对称。记其在此域上的闭包为 $\overline{A_R(f)}$，它从属于包含 $q_R(\operatorname{supp}f)$ 的每个开区 $O$ 的 $\mathcal W(O)$。

对参数开区 $V$，取所有实 $f\in C_c^\infty(V)$ 的闭图正交投影在 $\mathcal H\oplus\mathcal H$ 上的四枚有界矩阵元，在 $\mathcal H$ 上生成 von Neumann 代数 $\mathcal A_R(V)$。于是
$$
 \begin{aligned}
          \mathcal A_R(V)&\subset\mathcal W(W),\\
      U(\Lambda_u)\mathcal A_R(V)U(\Lambda_u)^*
              &=\mathcal A_R(V+(u,0)),\\
      U(0,0,v)\mathcal A_R(V)U(0,0,v)^*
              &=\mathcal A_R(V+(0,v)),
 \end{aligned}                                                      \tag{3}
$$
其中 $\Lambda_u$ 为 $t,x$ 上使 $s$ 增加 $u$ 的 boost。任意有限份 $V$ 内测试给出的有序乘积作用真空，所得向量均落在 $\overline{\mathcal A_R(V)\Omega}$。全篇不需要假定限制场本质自伴。

## 2　单位能带与法向动量同时分块

先以 $\phi(0)$ 记时空原点的磁点型。按[时样面 (2)–(3)](ikwedge.md)的热核夹逼，把指数换为实际磁上指数 $\beta<1$。具体地，$\|e^{-aH}\phi(0)e^{-aH}\|\le C a^{-\beta}$，$0<a\le1$，因为上下两层离中点各有距离 $a$，中点换成半径 $a/2$ 的有界预测再用 Cauchy。以小空间概率窗取点的能带极限可用同处一阶位移估计。令 $P_i=\mathbf1_{[i,i+1)}(H)$，则
$$
                \|P_i\phi(0)P_l\|\le C(1+i+l)^\beta .              \tag{4}
$$
用平移相位 $e^{itH-ixP_x-izP_z}$ 搬动该型。它对 $\mathcal D_\infty$ 上的两腿为光滑函数，因为任意固定阶导数在单位能带只多付 $(1+i+l)$ 的相应幂。真实时空涂抹与原磁场相同，用零时磁乘法和[能量稿][e]的时间识别。于是标量场的 Poincaré 协变也在点型意义成立，先作三维测试再用连续性即可。任何固定 Lorentz 变换与其逆都保持 $\mathcal D_\infty$，由谱锥上的能量比较。

在 (1) 中换为物理时间 $t$，将 $ds/dt$ 并入测试，写成 $\widetilde f(t,z)$。支撑上
$$
            x(t)=\sqrt{R^2+t^2},\qquad
                        |x'(t)|\le v<1.
$$
先按二次型作积分。对 $P_i A_R(f)P_l$，直接积分给上界 $C_f(1+i+l)^\beta$。若 $1+i$ 与 $1+l$ 之比离开某个依赖 $v$ 的固定紧带，则有任意 $m$ 阶的改进
$$
               \|P_i A_R(f)P_l\|\le C_{m,f,R}(1+i+l)^{-m}.         \tag{5}
$$
为证，把 $P_i,P_l$ 再分别沿 $P_x$ 切成左端为整数 $p,q$ 的单位带。只需 $|p|\le i+2,\ |q|\le l+2$。抽出标量相位
$$
                    (i-l)t-(p-q)x(t).
$$
当两能量之比足够悬殊时，相位的一阶导数模至少
$|i-l|-v(i+l+4)\ge c_v(1+i+l)$，有限个小带可放宽常数。其余各阶导数模至多 $C_{k,f,R}(1+i+l)$。剩余振幅中的 $H-i,H-l$ 及 $P_x-p,P_x-q$ 在各自带上均有界于一，$z$ 平移不动，故振幅的每个固定阶时间导数的算子范数至多 $C_{k,f,R}(1+i+l)^\beta$。在 $t$ 上重复非驻相分部积分，每次得到 $(1+i+l)^{-1}$。将至多 $C(1+i)(1+l)$ 枚块按三角不等式相加，先多分部若干次便是 (5)。这里没有把能带差大但能量比相近的情形也当成非驻相。

对 $N^j A_R(f)N^{-j-4}$，近比带的块范数至多 $C_{j,f,R}(1+l)^{\beta-4}$，每一行一列至多有可比于该带指标加一的块数；远比带用 (5)。分块 Schur 估计得 (2)。证明也适用于将整张加速面平移任意固定小向量。因而将支撑该面的测试测度与任意光滑非负紧支时空近似单位卷积，所得体场 $A_\epsilon$ 满足相同的一致界，且
$$
               A_\epsilon\psi\longrightarrow A_R(f)\psi
                           \quad\text{在 }\mathcal D_\infty\text{ 中}.
                                                                    \tag{6}
$$
可直接用整面平移是 $U(a)A_R(f)U(-a)$、两侧平移在每阶图范数强连续，取平均。此论证给出了与三维平滑方案相符的限制。

## 3　闭图从属与乘积真空向量

实窗下 (1) 对称，故可闭。记 $A$ 为闭包。取 $O$ 如第 1 节，先选 $q_R(\operatorname{supp} f)\subset O_0\Subset O$。对 $B\in\mathcal W(O)'$，以充分短的实时间光滑近似单位卷积其共轭平移，得 $B_\delta$。它和伴随均保持 $\mathcal D_\infty$，由时间卷积的所有阶有界交换子；且 $B_\delta\in\mathcal W(O_0)'$。对充分小的 $\epsilon$，体场 $A_\epsilon$ 的自伴闭包从属于 $\mathcal W(O_0)$，所以在 $\mathcal D_\infty$ 上与 $B_\delta$ 交换。由 (6)，
$$
                     A B_\delta\psi=B_\delta A\psi
                                \quad(\psi\in\mathcal D_\infty).
$$
固定 $\psi$ 先取 $\delta\to0$，强收敛和闭图给 $B\psi\in\operatorname{Dom}A$ 且 $AB\psi=BA\psi$。再用 $\mathcal D_\infty$ 是所取闭包的图核，得到在整个定义域的交换。对 $B^*$ 同样成立，故图投影的四个块在 $\mathcal W(O)$ 中。协变性因点型协变且共同核不变，取闭包、图投影后仍成立，得 (3)。

最后，任何与 $\mathcal A_R(V)$ 对易的投影，其在双份空间的对角作用都约化每个相应的闭图。取投到 $\overline{\mathcal A_R(V)\Omega}$ 的投影，它就在该对易子中，故每个限制场将这个闭子空间中属于其定义域的向量仍送入该闭子空间。真空及所有逐步乘积在共同光滑域，归纳即得有序积的断言。

[e]: ../../20261211-ising-kac-fold/modular/energy.md

## 4　变半径、单条轨道和离散横向集

可以直接取单条加速轨道，$R>0,z_0\in\mathbb R$，实光滑紧支 $h$，
$$
      A_{R,z_0}(h)=\int h(s)\phi(q_R(s,z_0))\,ds .                \tag{7}
$$
(2)–(6) 全部适用，平移式将 $z_0$ 换成 $z_0+v$。事实上第 2 节从来不对 $z$ 积分分部，$z$ 方向的平移酉只给因子一。固定 $z_0$ 后用一维积分即可，(2) 的常数对 $z_0$ 一致。实窗闭包从属于任意包住相应紧轨道段的开区的体代数。固定参数位置 $(R_j,z_j)$ 可取任意族，沿每条轨道取各自光滑时间测试，再用全部闭图块生成代数；支撑、共同光滑域、乘积真空和 boost 协变仍成立。无须先把横向参数集膨胀成开集。

还有以下光滑依赖。$R$ 取正紧段，$h$ 取共同紧支撑，在 $\mathcal D_\infty$ 的强图意义下
$$
     \|N^j \partial_R^k\partial_{z_0}^l A_{R,z_0}(h)\psi\|
              \le C_{j,k,l}\, p_{j,k,l}(h)
                        \|N^{j+4+k+l}\psi\| .                     \tag{8}
$$
$p$ 是有限阶光滑半范数。先在每对固定带上对点型积分求导。每次给一枚平移生成元的交换子，$R$ 导数另带 $\sinh s,\cosh s$ 系数。各带的粗幂只增加 $k+l$，换到 $t$ 参数再按 (5) 分部积分，各新增生成元同平移相交换，作用于能带的界不变。故有 (8)。在光滑向量上把两侧带截断送走，图范数尾部一致小（可多用任意阶输入、输出能量），逐阶积分导数即得强光滑性。允许与紧支变半径测试按参数测度积分，例如在若干固定半径或一列半径上取有限和。在允许的紧带内按有界全变差弱逼近横向测度，对每个光滑向量都有逐图范数收敛；这些陈述均在共同核上，不从图收敛本身推断闭图投影的强收敛。

更一般地，若轨道参数本身改作光滑曲线 $(R(s),z(s))$，在测试的紧支撑及其邻域有
$$
                       R^2>(R')^2+(z')^2 ,
$$
则按 (7) 作限制亦满足 (2)、(6) 与闭图从属。确实 $t'=R\cosh s+R'\sinh s>0$，空间速度模在该段有共同上界 $v<1$。把 $P_x,P_z$ **两者**都取单位带，此时每侧至多 $C(1+i)^2$ 枚。相位改为
$(i-l)t-(\mathbf p-\mathbf q)\cdot\mathbf x(t)$，谱锥给 $|\mathbf p|\le i+3$，同一远比估计仍任意快降。多付两个多项式次数由分部积分吸收。此时 (3) 把所选曲线送到变换后的曲线，未声称一般曲线本身被 boost 保持。
