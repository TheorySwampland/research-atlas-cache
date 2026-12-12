# 有序横窗同侧对易

沿用[支撑代数 (1)](../horizon/algebra.md)、[真空积 (1)–(3)](../horizon/product.md)的候选输入与记号。只加用 Poincaré 协变、楔对偶以及仿射剖面的几何。固定一条实际磁切线，坐标和度规为 $(u,v,y)$、$2du\,dv-dy^2$。

## 结论

任取实数 $c$ 和两枚闭集 $F\subset(-\infty,c]$、$G\subset[c,\infty)$，可无界、可共用端点。对 $L_F^\pm$ 表示全部纵移生成的代数，有
$$
 \boxed{\qquad [L_F^\sigma,L_G^\tau]=0
                       \quad(\sigma,\tau\in\{+,-\}). \qquad}          \tag{1}
$$
对有序的有限列闭窗，同侧的乘积等距因而与排列无关。允许任意换侧也得到同一等距。两个真空波的乘积只用到对应的一份张量子空间，尚未证明它等于 $\mathcal H_{F\cup G}$。交错的两份闭集也不在 (1) 的范围内。

## 仿射外楔

若仿射函数 $\ell$ 在 $F$ 上非正，则
$$
                       N_F^+\ \subset\ \mathcal M(W_\ell).
                                                                    \tag{2}
$$
确实写 $\ell=\ell_+-\ell_-$ 为正负部分之差。$\ell_+$ 在 $F$ 上为零，故在 $N_F^+$ 上 $\operatorname{Ad}V_{-\ell}=\operatorname{Ad}V_{\ell_-}$，由非负剖面的向内包含，后者把 $N_F^+$ 映进 $M$。这里可先截断 $\ell_\pm$，用强极限。于是 $N_F^+\subset V_\ell M V_\ell^*=\mathcal M(W_\ell)$。最后的仿射几何也见 08 [剖面 (3)](../../20261211-ising-c4-08-even-spectrum/ward/profile.md)。

对 $\epsilon>0$ 写
$$
   n_\epsilon=u-\epsilon y+\epsilon^2 v/2,\qquad
   \ell(y)=2(y-c)/\epsilon.
$$
由 08 [剖面域 (1)](../../20261211-ising-c4-08-even-spectrum/cut.md) 对仿射函数取上确界，
$$
 \begin{aligned}
       W_\ell&=\{u<0,\ n_\epsilon>-\epsilon c\},\\
       W_{-\ell}
           &=\{u<0,\ u+\epsilon(y-c)+\epsilon^2v/2>0\}.
 \end{aligned}                                                      \tag{3}
$$
两式均为开楔。取保持定向和时间定向的 Poincaré 变换
$$
       R_\epsilon(u,v,y)
            =\big(u+\epsilon(y-c)+\epsilon^2v/2,\ v,\ y+\epsilon v\big).
$$
有 $n_\epsilon\circ R_\epsilon=u-\epsilon c$，故
$$
          R_\epsilon W_{-\ell}
             =\{u>0,\ n_\epsilon<-\epsilon c\}
             =(W_\ell)' .                                           \tag{4}
$$

## 转角趋零

由 (2)–(4)，$N_F^+$ 与 $\operatorname{Ad}U(R_\epsilon)N_G^+$ 对易。对固定两个有界算子令 $\epsilon\downarrow0$，Poincaré 表示强连续，即得 $[N_F^+,N_G^+]=0$。任意两份纵移可再同作一次纵移，使位移全非负，此时两个算子仍各在原正侧代数内。这就给出 $[L_F^+,L_G^+]=0$。模共轭给两个负侧。

异侧若共用端点，取有界连续函数阈值逐点逼近阶跃函数。$b>0$ 部分有 $p(\{c\})=0$ 谱几乎处处，这是因为内部概率平移 $Y$ 后的这个量对 $dY$ 积分为零，见[支撑代数的末段](../horizon/algebra.md#几何范围)。因此阶跃的位移也为强极限，且任一有界阶跃若在 $F$ 上除去 $c$ 恒为 $s$，则在 $N_F^+$ 上的共轭是纵移 $s$。确实可按所需的 $s$ 在 $c$ 赋值，用连续函数逼近并保持 $F$ 上恒为 $s$，改变单点对强极限无影响。负侧同理。令阶跃在 $F,G$ 上分别为两份任意所需位移，作用在 $N_F^+$ 和 $N_G^-$ 的对易式，即得异侧结论。

由 (1) 及[真空积的一侧极限](../horizon/product.md#楔的一侧极限)，有序列上乘积等距的证明也允许共用端点。对每个因子的一侧任意有限个纵移的乘积，先把它放在最外层，再共同使用一枚对其余各窗为零、对本窗等于一的阶跃作该侧纵移并取弱极限，就能提取真空期望。逐个变量作有界强星逼近即可。若某窗只有单点，则该窗的代数本来只有标量。最后利用 (1) 将欲换侧的因子排到最右，作用于真空后由另一侧的真空波在 Hilbert 空间逼近，等距遂与侧别无关。
