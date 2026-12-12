# 静态面磁源在法向通量弱交换式中的消去

采用[共同代数 (1)–(3)](../traceprobe/common.md)、[二次位置型](trap.md)、[05 链式法则 (1)][chain]、[05 相对梯度][rank]及 t13v [偏移估计 (6)][offset]，保留所引候选前提。记 $\mathcal D$ 为正高度有界紧支读数的面预测的实线性张成，$\xi$ 为原始面磁迹，$M_h$ 表乘以 $\xi(h)$。以下 $h$ 为实光滑紧支窗。面权 $p,q$ 允许是实光滑紧支函数与 $1,y_1,y_2,|y|^2$ 的有限线性组合。所有算子配对都先取实向量。

对 $u,v\in\mathcal D$ 定义
$$
         C_p(h;u,v)=
            \langle L_p u,M_h v\rangle-\langle M_h u,L_p v\rangle .
$$
则
$$
 \boxed{\qquad
     C_p(qh;u,v)=C_q(ph;u,v)=C_1(pqh;u,v).
      \qquad}                                                      \tag{1}
$$
特别令 $L_p^h=L_p-M_{ph}$，有
$$
 \boxed{\quad
    \langle L_q^h u,L_p^h v\rangle-\langle L_p^h u,L_q^h v\rangle
                         =\langle\mathcal D_{q,p}u,v\rangle .
            \quad}                                                 \tag{2}
$$
这里 $\mathcal D_{q,p}$ 始终在无源的同一真面律下取。若一权含紧支项、另一权含二次项，则这两项间的右端只指无源的弱形式。对全平面严格正的纯二次多项式权，按[统一谱隙 (3) 的型界](trap.md)，$T_q-M_{qh}$ 可用闭型给出下有界自伴算子，在 $\mathcal D$ 上作用正是 $L_q^h$。本页不对这些有源算子的乘积给出共同域。

## 一阶偏移消去

先用 $m_t(h)=P_t\xi(h)$ 代替乘法中的 $\xi(h)$。在 $\mathcal D$ 上，这给有界的预测乘子。按 [05 相对梯度][rank]，在相应的能量测度 $M(dy)$ 下写 $D_y u$ 为预测的相对梯度，$B_t^x(y)=D_y u_t^x\ge0$。按 [05 链式法则][chain]，两项中 $D_y u D_y v$ 恰消去，所余
$$
 C_{p,t}(h;u,v)
     =E\int p(y)\,[vD_y u-uD_y v]\,
                 \left(\int h(x) B_t^x(y)\,d^2x\right)M(dy).
$$
可先取紧支通量权，再取二次截断。由于预测与 $m_t(h)$ 都有有限的[二次位置型](trap.md)，各项可用带权 Cauchy，左边按[二次权通量](../traceprobe/bracket.md)的强收敛。这给公式的全部允许面权。

在 $C_{p,t}(qh)-C_{q,t}(ph)$ 中，位置因子变成 $p(y)q(x)-q(y)p(x)$。对 $x\in\operatorname{supp} h$，
$$
      |p(y)q(x)-q(y)p(x)|\le C(1+|y|)|x-y| .
$$
将 $1+|y|$ 乘到 $vD_yu-uD_yv$，其对 $E M$ 有限的二次范数由 $u,v$ 有界和带权能量给出。另一端用[偏移 (6) 及绝对值版本][offset]，
$$
  \left\|\int |h(x)|\,|x-y|\,B_t^x(y)\,d^2x
                   \right\|_{L^2(E M)}
                   \le C t^{3/2}g_X(t)\|h\|_{L^2(d^2x)} .
$$
故两份带正高度乘子的弱式之差趋零。回到左端配对，$m_t\to\xi$ 用二次强收敛即可，因为另一测试乘子有界。得 (1) 的首个等号。再对 $q=1$ 换窗使用同一结论得第二个等号。

将 $L_p^h,L_q^h$ 展开，两乘法的交叉项互消，余下的一阶项恰为 (1) 中两式的差，无源项用[共同代数 (2)](../traceprobe/common.md)。对允许的混合权，该稿中紧支权与二次权的配对也可这样补充。先将二次权作大截断，紧支权固定。在 $\mathcal D$ 上通量按强极限取值，故左侧极限存在。若共同代数稿未对该组合给出作用值，则在此仅将右侧理解为极限的**弱形式**。对两枚纯二次以下的上述多项式，二次项彼此抵消，都是该稿已给出作用值的情形。

## 磁窗上的分布等式

把 (1) 中 $v$ 取为一，得到
$$
          \langle L_p u,\xi(qh)\rangle
               =\langle L_q u,\xi(ph)\rangle
                       \qquad (u\in\mathcal D).                    \tag{3}
$$
以 $q=(1+|y|^2)/2$、$p=1$ 为例，在仅以 $\mathcal D$ 测试的意义上，$T_q\xi(h)$ 等于 $H\xi(qh)$。由[正时间强入口](flow.md)中 (4)，正高度时两项还可比较到下一阶；原始磁窗不因此进入 $T_q$ 的型域。

(1)–(3) 适用于有号源。把 $h$ 缩成一枚面点时，原乘法范数不受这里的界控制，故以上公式没有直接推广到[点源能量](form.md)的非零强度域。

[chain]: ../../20261211-ising-c4-05/energy/chain.md
[rank]: ../../20261211-ising-c4-05/energy/rank.md
[offset]: ../../20261211-ising-kac-fold/generator/loss.md
