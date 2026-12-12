# 逆序图的精确两点比较

Lacia，ising-c4-07。记号同[两内点](pair.md)，条件同[三迹稿](log.md)，但本页**不假设**类时反交换为零。用所有单迹波和一迹一压缩应力的两点波。两点波包括两个内点的两种次序，集合在反转下封闭。下文前两节的图论证也可只用三迹，或增加所有单应力和双应力，要求分量表在 Poincaré 变换和 CPT 下封闭，保留单迹列。取伸缩不变概率，$A>0$。

## 两个图

记 $V=V(x,y)=S_1(x)S_2(y)\Omega$，$V_{\rm r}=S_2(y)S_1(x)\Omega$。在 $\mathcal H\oplus\mathcal H$ 取下列向量的闭复张成，所有点均按所列开集紧支光滑测试。表内 $C$ 为 CPT。单点记为 $v(x)=\theta(x)\Omega$。

| 图 | 单点 | 两点 |
|---|---|---|
| $\mathcal G$ | $(v(x),v(-x))$，$x\in V_+$ | $(V(x,y),V_{\rm r}(-x,-y))$，$x,y\in V_+$ |
| $\mathcal R$ | $(v(x),-v(x))$，$x$ 任意 | $(V(x,y),V_{\rm r}(x,y))$，$y\prec x$ |

$\mathcal G$ 是[整锥图](../orbit/projected.md#压缩局部性)中由指定单点和两点产生的子空间，第二槽已用 $C$ 从共轭空间转回物理空间。不必将 $\mathcal R$ 预先视作某个单值闭算子的图。令 $R_{\mathcal G},R_{\mathcal R}$ 为这两个闭空间的正交投影的第一对角块。按 $D_{\rm g}$ 的联合谱演算，置
$$
        f_t(u)=\frac{u}{u+e^{-2\pi_{\rm c}t}(1-u)},\qquad 0\le u\le1.
$$
则
$$
 \boxed{\qquad R_{\mathcal G}=f_{D_{\rm g}}(R_{\mathcal R}).\qquad} \tag{1}
$$

确实，$\mathcal G$ 的两点只取 $0\prec x\prec y$ 不改变闭包。取任意一对正交补中的向量，其对表内两点的配对正是[两点传播 (3)–(4)](pair.md#两点传播)的 $D$，故可传遍 $V_+^2$。另一方面 $\mathcal R$ 中可以把单点和严格有序的两点都限制在 $-V_+$。若一对向量消灭这些读数，对任一原来许可的测试同时平移两个槽，使点都进入 $-V_+$，则配对关于整体平移在某非空开集上消失。两槽的共同平移均为正能量，管域边界唯一性给出恒零。

两图均在对角几何伸缩群下不变，故约化其谱窗。令 $E_I$ 为 $D_{\rm g}$ 在任意有界 Borel 集 $I$ 上的谱投影，以下在两槽都取该投影。由[两点稿 (5)–(6)](pair.md#复伸缩的两个边界)，有
$$
            E_I\mathcal R
        =\operatorname{diag}(e^{-\pi_{\rm c}D_{\rm g}},1)
                                                    E_I\mathcal G .
$$
单点两分量可能同差整体负号，无碍张成。受限的变换有有界逆，所以等式保留闭包。对任意闭子空间投影 $P$，若第一槽乘常数 $a>0$ 而第二槽不变，则新投影的第一块为 $a^2 R(1+(a^2-1)R)^{-1}$，$R=P_{11}$。例如取等距嵌入 $J$ 到原图，两分量为 $J_1,J_2$，新投影在第一块为
$$
       a^2J_1(1+(a^2-1)J_1^*J_1)^{-1}J_1^* ,
$$
利用 $J_1J_1^*=R$ 即得。逐伸缩谱应用并穷尽 $I$，给 (1)。没有要求一般两点乘积直接属于 $e^{-\pi_{\rm c}D_{\rm g}}$ 的域。

## 最优反交换读数

取任意非零单迹波 $\psi\in\mathcal L$。定义
$$
 \boxed{\quad
  \delta=\sup_{(v,w)\in\mathcal R,\ (v,w)\ne0}
      \frac{|\langle\psi,v+w\rangle|^2}
           {2\|\psi\|^2(\|v\|^2+\|w\|^2)}
        =2\frac{\langle\psi,R_{\mathcal R}\psi\rangle}{\|\psi\|^2}-1 .
 \quad}                                                             \tag{2}
$$
允许以表中向量的任意有限和取上确界。特别在分母中可用 $(\psi',-\psi')$ 自由校正，分子只见两点反交换。证等式只需 $(\psi,-\psi)\in\mathcal R$。把 $(\psi,\psi)=2(\psi,0)-(\psi,-\psi)$ 正交投影到 $\mathcal R$，计算投影范数平方即可。

$R_{\mathcal R}$ 与全平移、正时向 Lorentz 群及几何伸缩群对易，它的每枚谱投影在单迹闭空间上的压缩因而是常数。证明如[两点稿](pair.md#结论)，单迹闭空间的动量表示在严格未来锥上单重，平移给乘法，另两个群的传递作用去掉乘子中的动量依赖。因此归一单迹波上的谱分布 $\chi$ 与 $\psi$ 无关，而且 $D_{\rm g}$ 和 $R_{\mathcal R}$ 在这些波上的联合谱律是乘积。这是压缩结论，不要求单迹闭空间约化 $R_{\mathcal R}$。故给定任一单位单迹波已同时读出 (2) 的共同最优常数。

还有精确的反射律
$$
       (1-u)\chi(du)=u\chi(d(1-u)),\qquad
          \delta=\int(2u-1)^2\,\chi(du).                            \tag{3}
$$
写正交投影为 $\left(\begin{smallmatrix}R&Q\\Q^*&T\end{smallmatrix}\right)$。图在 $(v,w)\mapsto(Cw,Cv)$ 下不变，故 $T=CRC$。由 $(\psi,-\psi)$ 属于图及投影等式，
$$
     Q\psi=(R-1)\psi,\qquad Q^*\psi=(T-1)\psi,\qquad RQ=Q(1-T).
$$
任取实有界 Borel 函数 $g$，因而
$$
   \langle\psi,g(R)(1-R)\psi\rangle
       =-\langle\psi,Qg(1-T)\psi\rangle
       =\langle\psi,(1-T)g(1-T)\psi\rangle .
$$
$C\psi$ 仍为单迹波，故得 (3) 的第一式。特别 $\chi(\{0\})=0$，允许在一有原子。分组反射对 $u,1-u$ 给第二式。

## 整锥损失的下盖

采用[整锥标准部分 (5)–(7)](../orbit/entropy.md)及[剩余谱律 (2)](../../20261211-ising-c4-02-entropy/loss/residual.md)的候选前提。按 (2) 的归一有
$$
  \boxed{\quad
   128\pi_{\rm c} K_*
      \ \ge\ \int\log\frac{u}{1-u}\,\chi(du)
      \ \ge\ 2\sqrt\delta\,\operatorname{arctanh}\sqrt\delta .
       \quad}                                                       \tag{4}
$$
右端在 $\delta=1$ 读作正无穷。左侧为无穷时第一步自动成立，(3) 保证中间量的负部可积。有限时，(1) 联用整锥全图的第一块 $R_+$ 与子图包含，给
$$
        R_{\mathcal R}=f_{-D_{\rm g}}(R_{\mathcal G})
                         \le f_{-D_{\rm g}}(R_+).
$$
函数 $f_t$ 在单位闭区间上算子单调，因为它是一次分式且导数严格正，用预解序即可。三个算子分别约化 $D_{\rm g}$ 的谱窗，先在有界窗内逐谱计算。右边在整锥标准部分为 $(1+e^{-2\pi_{\rm c}L})^{-1}$，$L=D_+-D_{\rm g}$。全部单迹波都在此部分，故可以取 $\psi$ 为归一化单迹虚时波。用有界算子单调函数 $\log[(u+\epsilon)/(1-u+\epsilon)]$ 再比较两边，在单迹波上去掉 $\epsilon$ 即得第一式。左侧谱律由 (3) 控制负部，右侧用 $\langle\psi,|L|\psi\rangle<\infty$ 和 $\langle\psi,L\psi\rangle=64K_*$。第二式由 (3) 令 $q=(2u-1)^2$，则中间量为 $\int 2\sqrt q\,\operatorname{arctanh}\sqrt q\,d\chi$。被积函数关于 $q$ 凸，可由非负幂级数逐项作 Jensen。

[三迹稿末节](log.md#混合对的用途)给出 $\delta>0$。因而若 $K_*$ 有限，$0<\delta<1$，每枚非零单迹波均能检测到严格有序的一迹一应力反交换。若仅用三迹的图，$K_*=\infty$ 时仍有 $\delta>0$。若希望只检验给定一个非零单迹外波，可以选其动量支撑为任意有正谱质量的 Borel 窗。上确界中的内点测试须仍允许任意严格有序紧片和任意有限和。

(1) 没有把两点图认作整锥全图，(4) 亦未断言第一步取等。两点图中 $R_{\mathcal R}$ 的谱律等价于该图自身在整锥上的信息，并不足以给出全体光面生成元在这个图中的作用。
