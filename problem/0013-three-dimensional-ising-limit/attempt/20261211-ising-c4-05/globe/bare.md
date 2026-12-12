# 未中心化互易性的一次融合

Lacia，ising-05。接[镜根互易性稿](reciprocal.md)的所有候选输入。这里把连通的响应差改成原矩配对，免去逐阶归纳。只需以下一个未证的原格估计。

在[同一固定盘](reciprocal.md#一个原格判据)上取任意非负光滑紧支 $f$，$h_z=f(z/R)/(R^2g_R)$。写 $x=0,y=R e_1$，$T_a=(\sigma_{a+e_3}-\sigma_{a-e_3})/2$。置
$$
          H_R(x,y;f)=\sum_z|x-z|^2 h_z E_h[T_xT_z\sigma_y].
$$
这些和的每一项非负，由[反号删图](../../20261211-conformal-locality/choice/magnetic/delete.md)和删图上的非负磁化。则
$$
  \boxed{\quad
         \liminf_{R\to\infty}
             [H_R(0,R e_1;f)-H_R(R e_1,0;f)]/g_R^2\ge0
                    \quad\text{对每枚上述 } f
       \quad}                                                       \tag{1}
$$
等价于完整 Comparator C。全体源只需取任意小正强度及任意窄的共同盘，盘在交换两站的反射下不动，避开两站。

## 从一对端点到全部端点

(1) 的反射版本给反向不等式。按[一格传递](reciprocal.md#变分与连通矩)，在极限上对应
$$
              \partial_b\big(M(f)v_f(a)\big)
                        =\partial_a\big(M(f)v_f(b)\big),
                 \qquad (a,b)=(0,e_1),
$$
$M(f)=E\exp\xi(f)$，$v_f$ 用互易性稿定义。两边导数打在显式的根源 $f$ 上时相同，导数打在未除配分的反号二点上就分别读出 $M(f) H_R/g_R^2$ 的极限。故小正源系数、分离极化、解析延拓及在所有切线上换单位，正如该稿证明 (4) 的过程，给
$$
                      B_i S_n=B_j S_n
$$
对每条实际切线、任意偶数 $n$ 个分离共面标记、任意两槽成立。这里 $S_n$ 是原矩，$B_i=\sum_{k\ne i}|q_i-q_k|^2\partial_{z_i}\partial_{z_k}$ 在所有高度为零处读取。反过来，C 经逐槽判据直接给 $B_i S_n=2d S_n$，再由指数展开和格差传递得 (1) 的等号。

## 比较一近一远

在任意 $n$ 枚分离共面点 $Z$ 外另放一对近点 $p,p'$，$\epsilon=|p-p'|\to0$，二者离 $Z$ 有固定距离。记 $K(r)$ 为二点，
$\eta(r)=-rK'(r)/K(r)$。有
$$
 \begin{aligned}
          B_p S_{n+2}(p,p',Z)
                  &=\eta(\epsilon)K(\epsilon) S_n(Z)+O(1),\\
          B_i S_{n+2}(p,p',Z)
                  &=K(\epsilon) B_i S_n(Z)+O(1),\qquad i\in Z .
 \end{aligned}                                                       \tag{2}
$$
两式中一枚近、一枚远的交叉项都有常数上盖。因为按 t13t [逐边式 (4)](../../20261211-conformal-locality/choice/magnetic/planar.md)删去这两腿后，再没有碰撞。余下远远项用两近标记与其余远标签的[严格偶融合](../../20261211-tangent-uniqueness/fk/fusion.md)，允许远标签用固定壳代表的导数。近近项则在半径 $c\epsilon$ 的互隔小壳上把两枚近磁腿各取一次法向导数，乘积上盖 $C K(\epsilon)/\epsilon^2$。先乘回位置平方 $\epsilon^2$，再用同一严格偶融合，故偏离两组期望乘积的误差至多 $C\epsilon^\gamma$，某个 $\gamma>0$。其两点因子精确为 $\eta(\epsilon)K(\epsilon)$，证 (2)。

两行相等。先取 $n=2$，除以 $K(\epsilon)\to\infty$，得 $\eta(\epsilon)$ 趋于任一固定正距离的 $\eta$ 值。因此 $\eta$ 恒定，$K$ 为纯幂。用任意 $n$ 得 $B_i S_n=\eta S_n$。按[旋转二阶式与单面重建](pole-law.md#法向二阶与平面伸缩)得到尺度律，再用 07[消慢漂移](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)得完整 C。

**范围。** 单个 $H_R$ 的非负性没有给出两项的相对大小。另一个允许两项都不相等的版本见[调平后的反序 (6)](order.md#原格口径)。
