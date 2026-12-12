# 固定一胞后另一胞的磁荷斜率

ising-04，Lacia。接 01 [斜率反测 (3)–(4)][slope]、[双窗单标 (1)–(2)][marker] 和 [两盒合并 (2)–(3)][join]。以下均为所引候选前提下的推导。这里不需要[磁簇条件 (1)](mark.md)，也不要求把两胞退到同样的磁荷。

## 单侧的精确约束

三维临界零场无限自由态任意实际磁切线，允许乘正常数。两枚非零非负有界紧支体窗 $h,k$，$J$ 为虚磁荷，$F$ 为首根倒数，设 $F(h+k)<1$。固定 $g>0$ 作共同单位。对 $0<t,s\le1$ 写
$$
   p=1/t,\quad u=gJ(th),\quad v=gJ(sk),\quad
   H(p)=g[J(th+sk)-J(sk)],\qquad
   d_h=1+(p-1)u'(p)/u .
$$
撇号只对 $p$ 求导。则 $d_h\in[0,1]$，且
$$
      \boxed{\qquad (-1)^j\partial_p^j[(p-1)H(p)]\le0
                                      \quad(j=1,2,\ldots).\qquad} \tag{1}
$$
尤其 $H+(p-1)H'\ge0$。更可在 $h$ 前乘目标剂量 $t_*$，把探测参数统一改为目标剂量的比例。本页选择 $t_*=1$。

证明先取光滑窗，令 $D,E,Q,b_h,b_k$ 为[共用矩阵][marker]中的两对角块、非对角块和两个磁标。取
$$
       V=(s^{-1}I-E)^{-1},\quad A=D+QVQ^*,\qquad
       c=b_h+QV b_k .
$$
合窗在首根前，故 $I-T$ 正定，$I-A$ 由 Schur 补严格正定。对同一个逆矩阵先消去第二块，恰得
$$
              H(p)=g\langle c,(pI-A)^{-1}c\rangle .
$$
对 $\lambda<1$，
$(p-1)/(p-\lambda)=1-(1-\lambda)/(p-\lambda)$，逐项求导即得 (1)。单胞取 $A=D,c=b_h$ 即得 $d_h\in[0,1]$。一般体窗用同一正磨光逼近，固定任一试验的首根余量，按[斜率反测][slope]对磁荷及各阶导数取极限。此式没有要求 $h,k$ 分离。

## 分离时的强制下盖

两胞各在最大范数半径不超过 $r$ 的盒内，中心最大范数距离 $R$，欧氏距离 $L$，取 $g=g_X(L)$ 为二点平方根。令
$$
         \delta=\max(r/R,u,v),\qquad
         \gamma>0
$$
为[双盒式][join]可用的相对误差指数，取 $\gamma\le1$。当 $\delta$ 充分小时，统一有
$$
      \boxed{\quad
       d_h(1+2uv+v^2)\ \ge\ uv-C v(u+v)\delta^\gamma .
       \quad}                                                     \tag{2}
$$
另一方向交换两胞。有界倍数的剂量不平衡允许同时使用 (2) 两次，而两个式子并不要求在同一探测点使用。

确实双盒式给出
$$
 \frac{H}{u}=1+v(u+v)(1+O(\delta^\gamma)),\qquad
 \frac{H'}{u'}=1+v(2u+v)(1+O(\delta^\gamma)).
$$
于是 (1) 的 $j=1$ 除以 $u$，代入 $-(p-1)u'/u=1-d_h$ 即得 (2)。特别 $u=v=\epsilon,\ r/R\le\epsilon$ 时两枚斜率均至少为 $(1-O(\epsilon^\gamma))\epsilon^2$。这里 $d_h$ 是退步后单胞磁荷的谱平均，定义与[01 式 (4)][slope]相同。

固定任意充分小的 $u$，若
$$
       r/R\le c_0 u^{1/(1+\gamma)},\qquad
                        gJ(k)\ge c_0 u^{1/(1+\gamma)},
$$
则在 $k$ 上选择 $v=c_0 u^{1/(1+\gamma)}$，由正分式严格递增可取到。取公共常数 $c_0>0$ 充分小，(2) 给出
$$
         \boxed{\qquad d_h\ge c\,u^{(2+\gamma)/(1+\gamma)} .\qquad}   \tag{3}
$$
这条单侧限制对另一胞的最终磁荷没有上盖要求。

## 单侧集中的排除

沿任意列 $r/R\to0$，设 $F(h+k)<1$，$gJ(h),gJ(k)\to\infty$。若把第一胞化为 $\bar h=h/F(h)$ 后满足[磁簇条件 (1)](mark.md) 的**第一行**，则矛盾。确实令 $\alpha=g A$ 为该行簇内的磁质量。对固定充分大的 $K$，取
$$
             t h=(1+K\alpha)^{-1}\bar h .
$$
由[磁标式 (4)](mark.md)，$u=1/(2K)+o(1)$。因最终磁荷发散，$F(h)^{-1}-1=o(\alpha)$，这由在任一固定正 $K$ 上同一计算的有界性得出。故 $t<1$，且谱变量 $\lambda$ 以 $\bar h$ 为单位时，正簇内一致有
$$
     \frac{p-1}{p-F(h)\lambda}
        =\frac{1+K\alpha-1/F(h)}{1+K\alpha-\lambda}\longrightarrow 1 .
$$
正簇补集的磁荷在该剂量为 $o(1)$。将上式按单胞磁荷作权平均即得 $d_h\to0$，与 (2) 在 $v=u$ 矛盾。此推论亦可直接用 01 旧下盖得到。(2)–(3) 的改进在于对**未**集中谱给出更大的必要亏损，而非在这一集中极限另加前提。

仍未由 (1)–(3) 排除两胞都有分散谱，故[强分枝条件 (1)][target]尚未在此证明。

[slope]: ../../20261211-c4-01-dilation-order/terminal/resolvent.md
[marker]: ../../20261211-c4-01-dilation-order/polar/marker.md
[join]: ../../20261211-c4-01-dilation-order/rank/join.md#两盒的合并
[target]: ../../20261211-c4-01-dilation-order/terminal/repulsion.md
