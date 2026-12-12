# 盘模能量的角动量矩阵

**后续边界。** [固定点反测 (1)–(3)](../finiteangle/gap.md)在本文的尺度固定分支也给 (3) 严格缺口。因而不再以证明此下盖为目标。改用[高角带耗散](../finiteangle/flow.md)。

Lacia，ising-06。采用[半轴对数 (1)–(5)](log.md)在实际三维临界磁切线上的候选前提。另用 02 [局部模能量 (1)][domain]、[单盘判据 (1)–(2)][orbit]及 12 [角谱导数 (2)][spin]和所列上游。与 02 讨论中的移动盘不同，以下使用单枚给定盘及其切楔，不对盘代数按半径微分。

## 三对角恒等式

取零心半径 $R$ 盘，外正则版本为 $D$，切楔 $W=\{R+x>|t|\}$。共同平移[半轴式](log.md)中的荷，以 $x=-R$ 的楔棱为准。$H$ 为物理时间能量，空间平移相位为 $-p_x x-p_y y$，$B$ 为过原点的 $x$ 向推进。记
$$
   \psi_R=X(iR,0,0)\Omega,\qquad
   v_0=\psi_R,\qquad
   v_{\pm m}=\frac{i^m R^m}{m!}(p_x\pm i p_y)^m\psi_R\quad (m\ge1).
$$
点波在此按前管延拓取值。下列标量只用二点，
$$
       G_m(R)=[z^m]K_X(2R\sqrt{1-z}),\qquad
       b_m=\tfrac12(m+1)G_{m+1}(R)\quad (m\ge0).
$$
取 $h_j=h_{v_j}$ 为半轴式 (1) 的唯一最小解，$a_j=\|h_j\|^2$。则所有 $a_j$ 均有限，$a_{-m}=a_m$，且
$$
  \boxed{\begin{aligned}
       \|v_{\pm m}\|^2&=G_m(R),\\
       a_m&=\big(m-\tfrac12 R\partial_R\big)G_m(R)
                            -\langle v_m,K_Dv_m\rangle,\\
       \langle h_{\pm(m+1)},h_{\pm m}\rangle&=-b_m,\\
       \langle h_j,h_k\rangle&=0\qquad (|j-k|>1).
  \end{aligned}}                                                     \tag{1}
$$
内积右线性。特别固定给定的 $X,R$ 时，半轴上两枚不必交换的光荷在这组有相位的最小解上的全部非对角内积由真实二点唯一决定。

先验域如下。用一枚实光滑概率面窗在半径 $h$ 抹开点，按式中空间多项式微分。未乘热因子的范数为 $O_m(h^{-m-\beta})$，来自二点滑动幂。乘 $e^{-RH}$ 后与 $v_j$ 的范数差为 $O_{m,R}(h)$，因为在谱上只多付 $hH$。真空在盘内和盘外各有固定小菱形，故用[局部模能量 (1)][domain]对 $|K_D|\ge L$ 的谱尾得
$$
                  C_{m,R}\big(h+h^{-m-\beta}e^{-c_R L}\big).
$$
取 $h=e^{-c_R L/(m+1+\beta)}$ 得指数尾，复多项式可分实虚施用。对 $W$ 同理。因此 $v_j$ 在两个模生成元的普通域。这个论证不对 $m$ 取一致常数。

$G_m$ 的第一式可直接以复空间点求导。取 $\psi_R$ 的平移 $(-R z,-iR z)$，$|z|<1$，其幂级数正为 $\sum_{m\ge0}z^m v_m$，各项旋转特征不同。其模平方为 $K_X(2R\sqrt{1-|z|^2})$。故 $\langle v_m,RH v_m\rangle=(m-R\partial_R/2)G_m(R)$，此处仅微分显式磁点。

在单磁的标量质量表示，$K_W= B+RH$，$B=iH\partial_{p_x}$。前式由楔向 $-R$ 平移，后式用测度 $d^2p/H$ 及 $V(s)f(p)=f(\Lambda_{-s}p)$。作用在 $v_m$ 上的 $B$ 只有两份相邻特征。向外一份只由 $e^{-RH}$ 的导数给出，精确为 $-(m+1)v_{m+1}/2$，$m=0$ 时正负各有一份。另一份用自伴性即可。盘的模群与圆心转动强对易，故 $K_D$ 的这些非对角内积均为零，并由横向反射保持 $a_m=a_{-m}$。合用[对数差的极化](log.md#两份有相位的条件)给出 (1)。

## 只保留一侧荷的检验

记 $H_{jk}=\langle h_j,h_k\rangle$。取 $P$ 为恒零投影、$E_A$ 或 $\mathcal B E_B\mathcal B$ 中任一项，定义
$$
      S_{jk}= \langle Ph_j,Ph_k\rangle =
       \begin{cases}
          0,& P=0,\\
          \langle A^{1/2}v_j,A^{1/2}v_k\rangle,&P=E_A,\\
          \langle B_{\rm cut}^{1/2}v_j,B_{\rm cut}^{1/2}v_k\rangle,
                    &P=\mathcal B E_B\mathcal B .
       \end{cases}
$$
这里 $B_{\rm cut}$ 指半轴式中的第二枚荷，区别于上节的推进 $B$。置
$$
    D_P=\sup_{\substack{\lambda\text{ 有限支撑}\\\lambda_0=0}}
       \left(2\Re\sum_{j\ne0}\bar\lambda_j(H_{j0}-S_{j0})-
           \sum_{j,k\ne0}\bar\lambda_j\lambda_k(H_{jk}-S_{jk})\right).
$$
由 (1) 只需 $a_j,\ j\ge1$、二点及至多一侧的荷。精确地
$$
 \boxed{\quad
       a_0=S_{00}+D_P+
         \operatorname{dist}^2\!\big((1-P)h_0,\
                  \overline{\operatorname{span}}\{(1-P)h_j:j\ne0\}\big).
       \quad}                                                       \tag{2}
$$
直接在正交补内最小化平方即得，不要求非零角 Gram 矩阵可逆。特别 $P=0$ 时两支互相正交，可分别用有限三对角矩阵求二次极值后取上确界。保留一侧时不把 $S$ 当三对角。

由 02 [单盘判据 (2)][orbit]，若每条实际切线上 $R=1$ 有
$$
                   \max_P\{S_{00}+D_P\}\ \ge\ -K_X'(2),             \tag{3}
$$
则得完整 C。因为这给 $\langle\psi_1,K_D\psi_1\rangle\le0$，开盘包含于外正则盘，模生成元的共同域上前者不大于后者。$K_X(2)>0$，可除以它采用该判据。式 (3) 只作充分条件，尚未控制 (2) 中的未投到部分，不主张即使固定点也须在 (3) 取等。

[domain]: ../../20261211-ising-c4-02-entropy/domain.md
[orbit]: ../../20261211-ising-c4-02-entropy/front/orbit.md
[spin]: ../../20261212-ising-12-scale-flow/spin.md
