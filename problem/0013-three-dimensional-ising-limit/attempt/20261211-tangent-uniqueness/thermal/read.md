# 从磁荷梯度的次项读出热荷

本页不要求尺度律。对每枚实际磁切线 $Z$ 及其任意固定正倍数，用[磁荷](../transport/charge.md) $Q_Z$ 和[热荷](charge.md) $H_Z$。热单位用同一枚非负紧支光滑概率窗 $\phi$ 的平方。以下结果用[孤立远腿](far-leg.md)、[热秩一](rank.md)及 t13w 的[多盒公式 (2)](../../20261211-scale-rigidity/response/addition.md)。

写 $\phi_r=\phi(\cdot-r e_1)$，$K_Z(r)$ 为轴向二点。定义
$$
 T_Z(r)=\mathcal L_Z\left((Z(\phi)^2-E Z(\phi)^2)Z(\phi_r)\right)
       =D^3Q_Z(0)[\phi,\phi,\phi_r]+2 E[Z(\phi)Z(\phi_r)] .
$$
$\mathcal L_Z$ 为远端线性磁泛函。则 $T_Z(r)>0$ 对充分大 $r$ 成立，且对任意实 Schwartz 源 $f$ 有
$$
 \boxed{\qquad
 H_Z(f)=\lim_{r\to\infty}
           \frac{D Q_Z(f)[\phi_r]-1+Q_Z(f)^2 K_Z(r)}{T_Z(r)} .
 \qquad}                                                            \tag{1}
$$
对支撑在固定盒、零场方差有固定上盖的实源，误差 $O(r^{-\eta})$，$\eta>0$。一般 Schwartz 源可同样取严格幂余量，常数允许依赖该源。

## 两种投影各保留一项

先取紧支源。写 $W=e^{Z(f)}/E e^{Z(f)}$，$q=Q_Z(f)$。恒等式为
$$
 DQ_Z(f)[\phi_r]-1=\mathcal L_Z((W-1)Z(\phi_r))-q E[W Z(\phi_r)] .
$$
对任意中心化的局部偶读数 $U$，都有
$$
 \frac{\mathcal L_Z(U Z(\phi_r))}{T_Z(r)}
                 =\Lambda_Z(U)+O(r^{-\eta}) E|U| .                 \tag{2}
$$
具体在格分母 $R$ 上，$T_Z(r)$ 的格对应量介于 $P(R,rR)$ 的两个固定正倍之间，下界用[孤立远腿 (1)](far-leg.md)在 $\phi$ 的两个正质量分离子盒上积分，其余项非负。上界先将两枚近端磁点的中心化积投到半径 $rR/4$，按[热秩一 (1)–(2)](rank.md)花 $C P(R,rR)$，远磁窗自身投到其半径 $rR/4$ 的盒面花 $C u_R g_{rR}$，整体磁荷花 $C/(u_R g_{rR})$。对 $U$ 先扣去中心化参考平方乘相应格热系数之比，按同样投影只剩 $O(r^{-\eta}P(R,rR))E|U|$，再送格极限。对一般固定柱函数的使用先从格逼近，最后由磁、热泛函的一次范数上盖延拓。取 $U$ 为 $W-1$ 的偶部，所需的一次范数至多二。

第二项需要把磁首项的误差压到热量以下。将[多盒公式 (2)](../../20261211-scale-rigidity/response/addition.md)第一行用于 $W$ 和 $Z(\phi_r)$ 的格对应量。两支撑以 $0,r e_1$ 为中心，半宽取同一固定大常数。第二项的格磁荷除以 $u_R$ 恰为一。由 $P(R,rR)$ 与分母的比较，得到
$$
       E[W Z(\phi_r)]=qK_Z(r)+O(T_Z(r) r^{-\eta}).                  \tag{3}
$$
若用普通磁秩一的任意正幂余量，未必足够得到 (3)。代回即得 (1)。

## 尾部

把 $f$ 截到半径 $l=r^\delta$。在 (2)–(3) 的证明里改用 $lR$ 为内半径，则 $P(lR,rR)\le C l^C P(R,rR)$，由[准乘](product.md)和[双侧幂](wedge.md)。磁、热单位的改变和局部范数也至多损失 $C l^C$，故预先固定足够小的 $\delta>0$ 仍有严格幂余量。截断改变分子、热荷和磁荷的误差小于 $r$ 的任意负幂，按[高斯接触稿 (4)](../field/envelope.md)的逐壳证明，热泛函也只有固定幂损失。分母另有固定幂下盖。这证明 Schwartz 版。

## 一个用途

[单侧包络](../field/one-side.md)的假设下，$T_Z(r)$、$K_Z(r)$、$Q_Z(\psi)$ 和 $DQ_Z(\psi)$ 在全族上均相同，因此**高斯基场的热荷也相同**。同样适用于其任一平移和按共同磁维数换算的伸缩。只用这一族热荷尚未给出[热响应稿 (3)](charge.md)恢复整场所需的非负小源开集。
