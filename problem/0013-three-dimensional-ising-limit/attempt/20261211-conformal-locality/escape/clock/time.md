# 加权真面能量实现局部时间平移

采用[锐时应力 (1)–(5)](potential.md)及其上游候选输入。$\mathcal A$ 为 t13v [因果菱形网 (5)](../../../20261211-ising-kac-fold/modular/wedge.md)，$\alpha_t(B)=e^{itA}B e^{-itA}$。取零时面上一枚圆盘 $O$，令 $Q_O$ 为相应开菱形。取实 $f\in C_c^\infty(\mathbb R^2)$，$f\ge0$，在 $\overline O$ 的开邻域上恒一。设 $L_f$ 为 $\mathcal E_f$ 初始预测核上的 Friedrichs 算子。令
$$
                         H_{f,O}=L_f-M_{V_{f,O}},
$$
其中有界实乘法取自[锐时稿 (2)](potential.md#去掉全部外侧奇性)。则 $H_{f,O}$ 自伴且有下界。

若 $B\in\mathcal A(Q')$ 且 $Q'$ 的从零到 $t$ 的全部时间平移闭包紧含在 $Q_O$ 中，则
$$
        \boxed{\qquad
             \alpha_t(B)=e^{itH_{f,O}}B e^{-itH_{f,O}} .
        \qquad}                                                     \tag{1}
$$
这里只要求 $Q'$ 是一枚开菱形。$V_{f,O}$ 可能读取整面，并未断言 $H_{f,O}$ 本身从属于菱形代数。

## 从应力交换子取回物理速度

在[锐时稿](potential.md)的 $\mathcal C$ 上，$\mathcal E_f$ 由非负对称算子 $-\mathcal R_3(f)$ 实现，因[通量 (1)、(7)](../../choice/comparison/flux.md)和[法向能量 (1)](../../../20261211-ising-c4-05/energy/normal.md)。因此可闭。闭型包含 $\operatorname{Dom} A^{1/2}$，在该域上与原式相同，因为 $\mathcal C$ 在 $A$ 的型域稠密且 $\mathcal E_f\le\|f\|_\infty \mathcal E_1$。这里没有要求退化速度的最小和最大型域一致。

先取 $B$ 在严格内核，且时间平移按算子范数无穷次可微。则 $B,B^*$ 保持 $\mathcal D_\infty$ 并连续作用，反复使用与 $A$ 的有界交换子即可。它们与 $O$ 外所有真面乘法对易，由局域性及内部紧余量。取 $\chi_R(x)=\chi(x/R)$，$\chi$ 光滑紧支、在单位球内为一，$R$ 充分大。则
$$
      \mathsf T(f)[u,Bv]-\mathsf T(f)[B^*u,v]
          =\mathsf T(\chi_R)[u,Bv]-\mathsf T(\chi_R)[B^*u,v]
                                 \qquad(u,v\in\mathcal D_\infty).
$$
确实 $\chi_R-f$ 的支撑严格类空分离于 $B$。先以时间紧支的近似单位磨光零时应力，每一项按[08 实时间应力 (1)–(4)](../../../20261211-ising-c4-08-even-spectrum/operator.md)的闭包从属和菱形局域性对易，必要时在空间和时间分割为小支撑。再于两端 $\mathcal D_\infty$ 配对中去磨光，锐时型按该稿的能带上盖连续。这里没有取锐时应力的自伴延拓。

对 $\chi_R$ 用[锐时稿 (5)](potential.md#交换子)。其 Hessian 至 $O$ 距离 $\gtrsim R$，一次积分范数一致有界，故有界乘法部分的交换子为 $O_B(R^{-1})$。另一方面 $\mathcal E_{\chi_R}$ 在 $\operatorname{Dom}A^{1/2}$ 上的每一对固定输入趋于 $\mathcal E_1$，由能量积分支配收敛。于是以 $\mathfrak h$ 表 $H_{f,O}$ 的闭型，对 $f$ 再用该稿 (5)，得
$$
       \boxed{\quad
         \mathfrak h(u,Bv)-\mathfrak h(B^*u,v)
                       =\langle u,[A,B]v\rangle
                           \quad(u,v\in\mathcal D_\infty) .
       \quad}                                                       \tag{2}
$$

## 型域的保持

先假设 $B$ 为上述光滑酉。令 $u=Bv$ 在 (2) 中，得
$$
          \mathfrak h(Bv,Bv)
             \le\mathfrak h(v,v)+\|[A,B]\|\,\|v\|_2^2 .
$$
给型加足够大常数，使之控制二次范数。$\mathcal D_\infty$ 含 $\mathcal C$ 且在型域中，故是型核。上式将 $B$ 延到整个型域上连续，$B^*$ 同理，(2) 亦由连续性推广。若 $v$ 在 $H_{f,O}$ 的算子域，则 (2) 对 $u$ 的右侧与 $\mathfrak h(B^*u,v)$ 都关于 $\|u\|_2$ 有界，故 $Bv$ 仍在算子域且
$$
                        [H_{f,O},B]v=[A,B]v .                      \tag{3}
$$
这一步用酉性，未把一个在型核上给出的弱交换子直接当作强算子等式。

对 $B_s=\alpha_s(B)$ 在整个时间段都可重复 (3)，使用同一 $f,O,V_{f,O}$。$B_s'=i[A,B_s]$ 按算子范数成立。于 $H_{f,O}$ 的算子域两端作配对，
$$
                e^{-isH_{f,O}} B_s e^{isH_{f,O}}
$$
的弱导数为零，由 (3) 正好消去。因此得到 (1)。

## 一般局部算子

先把 $B$ 换成自伴元，在稍大的严格内核中取实时间小支撑光滑概率窗的平移平均 $B^\epsilon$。平均按强积分取，算子范数的任意阶导数由核的相应 $L^1$ 范数控制，且 $B^\epsilon\to B$ 强收敛。对任一实 $a$，$\exp(i a B^\epsilon)$ 是上一节的光滑局部酉。对它应用 (1)，令 $\epsilon\downarrow0$ 后再在 $a=0$ 求导得到原自伴元的 (1)。一般 $B$ 由实虚部分解。全程只需要各时刻的菱形严格留在 $Q_O$，故 $t$ 正负均可。
