# 时间片与零时磁面代数

**条件候选。** 对任意实际切线，取[三层重采样](threeslice.md)、t13v [磁网](../../20261211-ising-kac-fold/modular/energy.md)及[楔交 (4)–(5)](../../20261211-ising-kac-fold/modular/wedge.md)的输入。令 $D_R$ 为零时半径 $R$ 的开圆盘，$Q_R=\{(t,x):|t|+|x|<R\}$。若 $O\subset Q_R$ 为含整个开底盘的任意开邻域，则
$$
 \boxed{\mathcal W(O)=\mathcal W(Q_R)=\mathcal M(D_R)
             =\bigvee_{r<R}\ \bigcap_{\overline Q_r\subset W}
                                                   \mathcal W(W).} \tag{1}
$$
$W$ 遍历楔，$\mathcal M$ 由单面乘法及局部条件重采样投影生成。底盘附近的实时间余量沿边缘可趋零。再用[局域温度代数](hotnet.md)的条件，有
$$
 \boxed{\mathcal T(O)=\mathcal T(Q_R)=\mathcal M(D_R)^\Gamma .}     \tag{2}
$$
取 $O$ 中含底盘的连通分量即够。由协变性两式适用于任意 Poincaré 像。未用固定点、共形协变或热核局部可积性。

## 1　三层有界函数穿越对易子

设 $D$ 为有界开矩形，$(-T,T)\times\bar D\subset O$，$B\in\mathcal W(O)'$。两端 $\xi,\eta$ 有有限能谱。取 $h<1/4$，$Z$ 为时间 $-h,0,h$ 在 $D$ 内的任意有界磁迹函数。对 $a>h$，定义
$$
             \langle f,Z(a)g\rangle=
                      E[\overline{f(X_{-a})}Z g(X_a)] .
$$
有全纯 $G(z)$，$|\Re z|<T,|\Im z|<1$，满足
$$
 \begin{aligned}
   G(t+ia)&=\langle\xi,B e^{itH} Z(a)e^{2aH}e^{-itH}\eta\rangle ,\\
   G(t-ia)&=\langle e^{2aH}e^{-itH}\xi,Z(a)e^{-itH} B\eta\rangle ,
                                        &&h<a<1,\\
   |G(z)|&\le C\|Z\|_\infty\exp(C h^{-C}) .
 \end{aligned}                                                       \tag{3}
$$
上盖与表示三层函数所需的分拆数无关。

先每层取有限划分，$Z$ 为三个指标的函数。对每个单项把三个投影乘法移至 $z-ih,z,z+ih$，按递增虚时间放入实零时刻的 $B$，矩阵元规则同[穿越热层稿第 2 节](thermaltube.md)。每过一线只需一层乘法与 $B$ 交换，这成立因为整层有界乘法属于对应的实时间柱代数。各层内全纯，连续边值相同，得到拼接。按系数求和。由 Markov 性，外侧两式立即成立。

不能直接对所有划分单元数求和。固定虚高度，在 $B$ 左右选一侧使该侧每层距 $B$ 至少 $h/3$，称远侧，另一侧称近侧。允许空侧。在每一侧将外端放在虚时间绝对值二处，乘回的能量指数和实平移只使外端向量范数增加固定倍数。三层的公共实平移可以移到外端和 $B$ 上，后者范数不变。

固定远侧所有层的联合划分单元 $C_j$，先把近侧求和，得到绝对值至多 $\|Z\|_\infty$ 的近侧多时刻函数。其在切面上的向量范数至多 $\|Z\|_\infty$ 乘近侧外端范数，因为是给定切面磁迹后的条件预测，条件期望是二次压缩。远侧向量是外端向量乘 $\mathbf1_{C_j}$ 的同类预测，范数至多
$$
                  \exp(C h^{-C})\,P(C_j)\|\text{远侧外端}\| .
$$
事实上与任意切面向量配对时，事件和切面及远端面相隔至少 $h/3$。原格上按直径 $ch$ 分片，用共同钉扎赔率逐片比较两张端面联合记录与事件，片数 $O(h^{-2})$。于是可提出所写的概率，再用 Cauchy 支付两端的乘积。极限对磁迹柱传递后用单调类。无远侧层时用概率一。两向量间只需 $\|B\|$，对 $j$ 求和即得 (3)。穿越线上可取连续极限。

一般 $Z$ 用每层递增有限划分的条件均值逼近。范数共同上盖使全纯函数族正规。对每个外侧 $a>h$，由原联合律下有界收敛及端点乘积可积得 (3) 的两式。解析唯一性保证同一极限，证毕。

## 2　向真实时间片收缩

取 $U\Subset V\Subset D$，投影 $Q=Q_{U,V}$。用三层重采样 (1) 的 $W_h$ 作上节 $Z$。当 $|\Im z|>h$ 时，(3) 前两式中的 $Z(a)$ 距 $E_a Q E_a$ 在算子范数下至多 $C e^{-c/h}$，因此有与 $h$ 无关的常数上盖。$0<|\Im z|\le h$ 时，用 (3) 末行及三层函数上盖，
$$
           \log^+|G(z)|\le C(1+|\Im z|^{-C}).
$$
由[局域温度代数第 1 节](hotnet.md)的初等解析界，函数族在整个矩形正规。此处只用那一节的一般复分析证明。令 $h\downarrow0$，外侧两式都把 $Z(a)$ 换成 $E_a Q E_a$。在 $t=0$ 从两边令 $a\downarrow0$，共同极限给
$$
                       \langle\xi,BQ\eta\rangle
                           =\langle\xi,QB\eta\rangle .
$$
有限能谱稠密，$B$ 任取，故 $Q\in\mathcal W(O)$。不需要 $B$ 光滑，也没有对奇异的体层权取强算子极限。

## 3　盘内一般投影

上节对紧含盘内的矩形 $D$ 均适用。取 $B\in\mathcal W(O)'$。它与盘内所有乘法对易。固定 $0<s<t<R$，分成 $u=D_s$、$e=D_t\setminus\overline D_s$、$c=D_t^{\rm out}$，按 t13v [纤维分解](../../20261211-ising-kac-fold/modular/factor.md)乘平方根密度，化为
$$
               \int^\oplus L^2(\pi(du\mid e))\otimes
                       L^2(\pi(dc\mid e))\,\pi(de).
$$
因乘法对易，$B$ 逐 $(u,e)$ 为第二因子的有界算子。若在 $D_s$ 内任取小矩形 $A\Subset V\Subset D_s$，上节给出与 $Q_{A,V}$ 对易。在此表示中该投影在 $A$ 纤维上投到严格正的单位向量，对 $c$ 为恒等。具体给定 $u\setminus A,e$ 后，原投影使用的条件密度分母正由平方根换测度消去，改为把 $\pi(dA\mid V\setminus A)$ 与 $\pi(dA\mid u\setminus A,e)$ 的密度比开方。因此 $B$ 的矩阵元可忽略 $A$。用依 $e$ 可测的可数正交基取矩阵元即可。

任意有限个互离的此类内矩形，给定盘内剩余记录时联合律等价于条件边际乘积，由正距比较逐片得出。于是各自可忽略便可同时忽略。用边长 $\delta$ 的方格盖盘，在 $D_s$ 内部留下的方块各退 $\epsilon$，可忽略所有退缩块。剩余资料包含 $e$，其余局限在圆周 $C\delta$ 带和网格 $\epsilon$ 带。对与本平面有正距的任一有界紧支体场柱读数，给定 $e$ 后再给这些记录的条件互信息至多
$$
               C\delta^{2\alpha-1}+C_\delta\epsilon^{2\alpha-1}.
$$
按 t13s [片迹 (3)](../../20261211-tangent-uniqueness/fk/subplane.md)的分块法，圆周带只用 $O(\delta^{-1})$ 枚直径 $O(\delta)$ 的块。给定曲边片时可先由有限矩形的内核穷尽，面边线无面积。先令 $\epsilon\downarrow0$ 再令 $\delta\downarrow0$，由条件 Pinsker，任何上述有界矩阵元与所有体场柱在给定 $e$ 后独立。此类柱在整个场资料中稠密，故矩阵元只读 $e$。这证明 $B$ 在每个 $e$ 上为 $1\otimes B_e$。

因此 $B$ 与 $Q_{D_s,D_t}$ 对易，也与支撑及参考片紧含在 $D_s$ 的一般局部投影对易，后者经相同换测度后只作用在第一因子上。任取 $s,t$ 即给出 $\mathcal M(D_R)\subset\mathcal W(O)$。反向由 $\mathcal W(O)\subset\mathcal W(Q_R)$ 及楔交 (5)。遂证 (1)，再用热网识别得 (2)。

对于两者均不需先作外楔完备化。关于对偶和扇区的精确范围见[局部对偶](dualdisk.md)。
