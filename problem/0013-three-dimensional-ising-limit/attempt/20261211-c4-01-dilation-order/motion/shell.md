# 用第二根余量比较任意大虚磁荷的外点

ising-01，Lacia。候选。固定三维临界最近邻单位耦合零场无限自由格。采用 05 端[清环屏障 (1)][barrier]、本端[递增读数的相对投影 (3)–(5)][relative]、[正分式表示 (2)][pick]和所引全尺度工作输入。允许第一根的余量任意小。**没有对最终的 $g_RJ(v)$ 作上盖假设。** 这里以第二根的余量支付一次余项，仍未去掉这一费用。

## 结论

取非零有限非负站表 $v$ 支在 $Q_r(o)$，$r\ge1$，其首枚正特征根倒数 $F=\lambda_1(v)<1$。正根按重数排列，记 $d_2=1-\lambda_2(v)^2$。沿 $0<t\le1$ 设
$$
   q_x(t)=\frac{E[\sigma_x\sin(t\sigma(v))]}{E\cos(t\sigma(v))},
   \qquad J(t)=\lim_{|y|\to\infty}\frac{q_y(t)}{G(o,y)},
   \qquad L_x(t)=\frac{q_x(t)}{G(o,x)} .
$$
记 $g_s^2=G(o,o+\lfloor s\rfloor e_1)$。取 $|x-o|_\infty\in[R,2R]$，在两者之间选整格 $s$，$8r\le s\le R/C_0$。存在只依赖模型的 $\gamma,c,C>0$ 和 $C_0$，若
$$
          D=(s/R)^\gamma+\frac{g_s |v|}{d_2}\le c,
          \qquad |v|=\sum_i v_i ,
$$
则
$$
 \boxed{\qquad
     \left|\frac{q_x(t)}{G(o,x)J(t)}-1\right|\le C D
                         \qquad(0<t\le1).
 \qquad}                                                        \tag{1}
$$
若 $g_s J(1)\ge c_0$，$c_0>0$ 为下文固定的模型常数，设 $t_0$ 唯一满足 $g_s J(t_0)=c_0$。则更有
$$
  \boxed{\qquad
     \left|\frac{q_x^{(k)}(t)}{G(o,x)J^{(k)}(t)}-1\right|
               \le C D
      \qquad (t_0\le t<1/F,\ k=0,1,2,\ldots).
  \qquad}                                                       \tag{2}
$$
同一误差适用于首极点的两份正质量比。第一根不要求与一有正距，$k$ 也不需先固定。若一开始是 $F(v)=1$，取 $d_2=1-\lambda_2(v)^2>0$，则 (1) 读 $t<1$，(2) 仍适用，首根的外点法向与远端法向同样满足 (1) 的比值界。

特别地，$R/r$ 充分大且 $g_R |v|/d_2$ 充分小时，取 $s$ 为 $R$ 的合适固定小倍数即有
$$
            q_x(1)\asymp g_R^2 J(1).                              \tag{3}
$$
这是未截断的线性下盖与上盖。如果 $r/R\to0$ 且 $g_R|v|/d_2\to0$，可令 $s/R\to0$ 充分慢，由[滑动幂][power]得 (1) 的误差趋零。这里允许 $g_RJ(1)$ 趋无穷。

## 在一个剂量截停

先对所有 $g_s J(t)\le c_0$ 的剂量证明
$$
                 L_x(t)=J(t)\big(1+O((s/R)^\gamma)\big).          \tag{4}
$$
由[清环屏障 (1)][barrier]，给定 $\partial Q_s(o)$ 全正时虚源 $tv$ 的相位足够小。故
$$
 U=E[\sin(t\sigma(v))\mid \partial Q_s(o)]/E\cos(t\sigma(v))
$$
是中心化递增函数，磁荷 $\ell(U)=J(t)$。由最近邻条件独立，$q_x(t)=E[U\sigma_x]$。在[递增投影 (3) 后的协方差式][relative]取外函数为 $\sigma_x$，正得到 (4)。常数不随 $t,v,r,s$ 改变。若 $g_sJ(1)<c_0$，这已证 (1)。其余情形用严格递增性定义 $t_0$，$F(v)=1$ 时用首极点有正质量。

核对最后一项。在原格固定有限表，取源内任一站 $i$，用[双流删图式 (2)][delete]写对站 $i,y$ 的截断二点乘 $M^2$。在 $iy,\varnothing$ 双流下，要求第一色在连接 $i$ 与整张站表的固定有限树上各边均有正重数，有与远站 $y$ 及有限宿主无关的正概率。给定每条边的奇偶后，边重数是各自相应奇偶的独立 Poisson 变量，故可逐边给下界。此时带标分量删去全部源，删图配分等于一。于是乘 $M^2$ 的式子至少为 $c_v G(i,y)$。先自由耗尽再取根处，得到两站正弦分子乘积的同一下盖。送 $y$ 至无穷即得远端分子非零，正性由首根前非负得到。对实际切线改用[远端 Rayleigh (1)][remote]和固定密度逼近，其常数在共同有界支撑及振幅内可统一。

## 正分式的同一放大率

在 $0<t<1/F$ 有
$$
   L_a(t)=\int \frac{t}{1-t^2 u}\,d\nu_a(u)
          \quad(a=x,\infty),\qquad L_\infty(t)=J(t).
$$
两份正测度的支撑都在 $\{0\}\cup\{\lambda_j^2\}$ 内。总质量分别为 $G(x,v)/G(o,x)\lesssim |v|$ 及 $|v|$。这是[单腿正实部表示 (2)][pick]，原格有限支撑时各函数均是整函数之比，允许在零点有测度质量。若首根重合，次根所给的余量仍上盖所需的费用。

将最大支点 $u_1=F^2$ 单列，记
$$
  T_a=\int_{[0,u_1)}\frac{t_0}{1-t_0^2u}\,d\nu_a(u),\qquad
      0\le T_x+T_\infty\le C\,\frac{|v|}{1-t_0^2\lambda_2^2}.
                                                                    \tag{5}
$$
因 $t_0\le1$，右侧至多 $C |v|/d_2$。由 $J(t_0)=c_0/g_s$ 和 (4)，两个首项在截停处都等于 $J(t_0)(1+O(D))$。

对 $K(t,u)=t/(1-t^2u)$，$t\ge t_0$ 且 $t<1/F$ 时，
$$
          A_k(t,u)=\frac{\partial_t^k K(t,u)}{K(t_0,u)}
                    \quad\text{随 }u\in[0,u_1]\text{ 非减}.
$$
确实把分母的几何级数归一成 $n=0,1,\ldots$ 上的概率，概率权正比于 $(t_0^2 u)^n$。上式是
$$
             t^{-k}(2n+1)_{\underline{k}}(t/t_0)^{2n+1}
$$
的平均，降阶乘在 $k>2n+1$ 时取零。被积数非负且非减，概率随 $u$ 按随机序非减。于是对 $a=x,\infty$ 同时有
$$
   L_a(t_0)-T_a
           \le \frac{L_a^{(k)}(t)}{A_k(t,u_1)}
           \le L_a(t_0) .                                         \tag{6}
$$
$u_1>0$，分母严格正。代入 (4)–(5) 得 (2)，同时也给 (1) 剩余的区间。首极点比例只取 (6) 左端的首项即可。

## 只对一侧付余项

若只求下盖，在 (6) 取 $x$ 的左端和 $\infty$ 的右端，便不需 $T_\infty$。仅假设 (4) 的相对误差上盖为 $\epsilon<1$ 时，
$$
        \frac{q_x^{(k)}(t)}{G(o,x) J^{(k)}(t)}
                \ \ge\ 1-\epsilon-\frac{T_x}{J(t_0)} .
                                                                    \tag{7}
$$
仅求上盖时可换成 $(1+\epsilon)/(1-T_\infty/J(t_0))$，后者只需 $T_\infty<J(t_0)$。故 (1) 中的第二项也可用截停处两份实际余项的相对大小代替。(7) 还说明，若 $R/r\to\infty$ 而某点的最终比趋零，取任意 $8r\le s=o(R)$ 后必越过截停剂量，且在 $x$ 处除首极点以外的项占截停读数的比例必趋一。特别在固定足够大的倍距，反例需 $1-t_0^2\lambda_2^2\lesssim g_s|v|$。若 $F=1$ 也可直接用于首根法向。

在实际切线上，$v$ 可取非负非零有界紧支体窗。把 $q_x,G(o,x)$ 分别换成 $m_f,G(f,o)$，其中 $f$ 是支在所指环内的任意非负光滑概率探针。先在原格取加权平均传 (4)，再用切线上的正分式作余下推导。原格场单位 $U$ 下，站角总质量为 $U|v|$，原格 $g_s$ 乘 $U$ 对应物理长度下的 $g(s)$，故费用乘积不变。用[磁荷传递 (2)–(3)][charge]、[分离二点][point]及首根单纯性，门槛取一份严格余量。每个固定 $k$ 的式子有共同常数，故在切线上也可合取全部 $k$。由 $s$ 与 $R$ 可预留长度余量，格上取整不影响结论。

应用时若有一列源留在固定区域且第二倒根一致小于一，远移到充分大的倍距便可使用 (1)。若源本身逐渐铺开，仍要核对 $r/R$ 及质量费用。没有由此排除首两根几乎重合且所见第一根质量消失的情形。

## 用截停斜率代替总质量

不再假设 $D$ 小，只要求 $s/R$ 小且已到截停剂量。用[任意正增量 (1)](increment.md)在 $t_0v$ 处取增量 $v$，同时得到
$$
       |L_x(t_0)/J(t_0)-1|,\quad |L'_x(t_0)/J'(t_0)-1|
                              \le\epsilon=C(s/R)^\gamma .
$$
令
$$
   A=\frac{t_0J'(t_0)}{J(t_0)},\qquad
   B=\frac{1+t_0^2\lambda_2^2}{1-t_0^2\lambda_2^2},\qquad
   \delta=\epsilon+(1+\epsilon)B/A .
$$
则 $\delta<1$ 时
$$
 \boxed{\qquad
   1-\delta\ \le\ \frac{L_x(t)}{J(t)}
          \ \le\ \frac{1+\epsilon}{1-B/A}
                \qquad (t_0\le t<1/F).
 \qquad}                                                        \tag{8}
$$
同一式对任意正阶导数及首极点质量比成立。下盖不需预设 $\delta<1$。因此只要 $A/B$ 大于一枚固定的 $1+\eta$，且 $s/R$ 足够小，便有未截断的双侧常数比较。

证明在截停处按 $K'(t_0,u)$ 加权两份正测度。因为 $t_0K'(t_0,u)/K(t_0,u)\le B$ 于次根及其后，$x$ 侧与远端在这些支点的导数至多为 $(1+\epsilon)B J(t_0)/t_0$ 和 $B J(t_0)/t_0$。而对 $k\ge1$，
$$
                  \frac{\partial_t^k K(t,u)}{K'(t_0,u)}
$$
仍随 $u$ 非减。用 (6) 的几何级数证明，此时把概率再按 $2n+1$ 加权，降阶乘也除以 $2n+1$，其余比率只差 $t_0$ 常数。故以导数为基准重做 (6)，首支点下盖和全质量上盖给出 (8) 的导数版。对一次导数积分并加回 $t_0$ 的值即为 (8)。

此条件能从磁荷本身的对数导数读取。由 Cauchy 有
$$
   A\ge \frac{2J(t_0)}{t_0|v|}-1 ,
$$
因为 $J(t_0)/t_0=\int(1-t_0^2u)^{-1}d\nu_\infty(u)$，$J'(t_0)=2\int (1-t_0^2u)^{-2}d\nu_\infty(u)-J(t_0)/t_0$。若在 $s=o(R)$ 的一列试验上最终比趋零，(8) 因此还迫使
$$
       \frac{t_0J'(t_0)}{J(t_0)}
                 \le (1+o(1))\,
                      \frac{1+t_0^2\lambda_2^2}{1-t_0^2\lambda_2^2}.
$$
可在每枚满足 $8r\le s=o(R)$ 的中间尺度上作此检验。对原格或切线，(4) 先由屏障与相对投影独立得出，[任意正增量 (1)](increment.md) 本身不使用 (8)。

[barrier]: ../../20261211-ising-c4-05/zero/barrier.md
[relative]: ../terminal/monotone.md
[pick]: ../../20261211-conformal-locality/choice/magnetic/odd.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[point]: ../../20261211-tangent-uniqueness/field/point-zero.md
[power]: ../../20261211-tangent-uniqueness/rigidity/upper.md
[remote]: ../../20261211-scale-rigidity/zero/remote.md
[delete]: ../../20261211-conformal-locality/choice/magnetic/delete.md
