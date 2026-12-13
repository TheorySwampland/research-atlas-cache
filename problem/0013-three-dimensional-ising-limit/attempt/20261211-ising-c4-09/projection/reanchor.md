# 任意删量用同一中央方向补回后，逐位置比较新旧法向

Lacia，ising-max-09。候选。接[中央体标 (1)–(4)](palm.md)（4c9eb4af）、[穿根系数 (1)–(2)](continuity.md)及[补偿 (5)](recharge.md)（688a480d）、[混合内外标](narrow.md#一张面使配分比很小)（0e9fbfa7）、04 [反向 (2)](../../20261211-scale-information/contact/reverse.md)（1821504f）及[无宿主两点 (1)](../../20261211-scale-information/contact/extend.md)（cd70f268）。同表亲和度 (2) 控制标记方向上的平均，下面保留全部中央位置，即使该点处根本没有标记。

## 逐点结论

取中央体标稿的两张好面，小面 $P$，大面 $P_*$，大面单位为小面单位的 $32$ 倍。$F(f)=1$，$v=f|_P,\ v_*=f|_{P_*}$，$H_i(u)=D_iJ(u)$。$b\le f/4$ 支在 $Q_{1/8}$，满足该稿 (1)，$\alpha=D F(f)$，$d_b=\alpha(b)$。另用
$$
    F(v_*+\eta b)<1,\quad J(v_*+\eta b)\le C,\qquad
            \sup_i D_b\log H_i(v_*+\eta b)\le C                  \tag{1}
$$
于一个固定 $\eta>0$。例如[有源方向 (4)](active.md)（33b250bf）的两份逐点势有上盖的中央方向满足 (1)，包括有量的补偿方向。确实对大面，微观档与小面相同，其余档用 $D_bJ(v_*)\lesssim1$ 和 $g_s$ 几何和。用 04 [方向容量](../../20261211-scale-information/contact/capacity.md)及[局部增量 (4)](../../20261211-scale-information/contact/load.md)（f2c24132）在共同可加长度内缩一半即可。任一下底表对数导数也有上盖，用局部增量 (1) 的准单调。

给定任意 $0\le a\le f$，写
$$
    \epsilon=\alpha(a)/d_b\to0,\qquad r(a)=R_{f-a}(b),\qquad
    f_a=f-a+r(a)b,\qquad \alpha_a=D F(f_a).
$$
删后仍恰根时 $r=0$。设 $a_N=a|_{Q_6},\ a_F=a-a_N$。则
$$
   \boxed{\qquad
       \frac{\alpha_a(i)}{\alpha_a(b)}
        =(1+o(1))\frac{\alpha(i)}{d_b}
                       \frac{H_i(v_*-a_N)}{H_i(v_*)}
                         \qquad(i\in Q_{1/8}).
          \qquad}                                                     \tag{2}
$$
误差逐点相对一致，亦可按体标几乎处处读。即使 $H_i(v_*-a_N)/H_i(v_*)$ 很小也不损失相对精度。特别若 $a$ 离指定中央点集有固定正距，在该点集上末项就是 $1+O(\epsilon)$，由无宿主两点上盖及下文 (4)。

## 先补远端

由首根支撑平面，$r(a)\le\epsilon$，同样适用于任一下删量。以小面写 $k=f-v$，$S=M(v+k)/(M(v)M(k))$。对每枚远位置 $j\notin Q_6$，原根处 $-D_j^kS\asymp\Gamma_{oj}(k)$，由 04 反向 (2)。同时 $-D_b S\asymp1$，两类导数之比恰为 $\alpha(j)/d_b$。故
$$
             q_o(k)-q_o(k-a_F)
                     \le\Gamma_{o,a_F}(k)\lesssim\epsilon .
$$
上界用根前非负系数。沿外表删除的全段，两侧各自根前，深度只减，混合内外标及单导数上盖给
$$
  S(v,k-a_F)=O(\epsilon),\qquad
  -D_i^v S(v,k-a_F)=-D_i^v S(v,k)+O(\epsilon H_i(v))
                                                \quad(i\in Q_{1/8}).
$$
所以把外表删量补回的第一步沿 $b$ 增加 $r(a_F)$，内荷总变差 $O(\epsilon)$。在小面中央增加时贴面深度至多乘固定倍，按[内标 (4)](anchor.md)（7add726b）及补偿 (5) 后的论证。由 (1) 及穿根系数 (2)，中央的归一导数相对只变 $o(1)$，$H_i$ 只变 $1+O(\epsilon)$。在新的恰根 $f_{a_F}=f-a_F+r(a_F)b$ 处比较两类内标即有
$$
           \frac{\alpha_{a_F}(i)}{\alpha_{a_F}(b)}
                         =(1+o(1))\frac{\alpha(i)}{d_b}
                          \qquad(i\in Q_{1/8}).                    \tag{3}
$$
两次计算配分分母均用当时的实际内外份。未比较两张面的配分大小。

## 在同一个新根上换面

大面以下先记录
$$
     \boxed{\quad H_i(v_*)\lesssim\alpha(i)/d_b\quad(i\in P_*),
           \qquad J(v_*)-J(v_*-a|_{P_*})\lesssim\epsilon .\quad}  \tag{4}
$$
对 $i\in P_*$，把 $P_*$ 纳入以 $i$ 为心的半宽 $128$ 盒。由 $J(v_*)\le C$ 和[单调权 (5)](../arbor/product.md)（35993015），$H_i(v_*)\lesssim L_{128}(i;f)$。在以 $o$ 为心、距 $P_*$ 固定正距的固定体积环上可取 $j$ 使 $L_{128}(j;f)\lesssim1$，用 04 [测试矩 (1)](../../20261211-scale-information/contact/test.md)（f2feb2f7）及固定倍比较。04 [共同外标 (1)–(3)](../../20261211-scale-information/contact/harnack.md)（6fa2cc58）给 $\alpha(i)/L_{128}(i;f)\asymp\alpha(j)/L_{128}(j;f)$。对中央点也有同一比较，且 $L_{128}(i;f)\asymp H_i(v)$ 在中央由固定倍及 $J(v)$ 上盖得到。对 $b$ 积分知共同系数 $\asymp d_b$。得第一式，再由正系数积分得第二式。

现在大面内表从 $v_*'=v_*-a_F|_{P_*}+r(a_F)b$ 起走。外表固定为 $(f-a_F)|_{P_*^c}$。从这一恰根先删 $a_N$ 再沿 $b$ 加 $r(a)-r(a_F)\ge0$ 至根，内表所有中间点都受 $v_*+\epsilon b$ 控制，且离贴面带有固定正距。此处后一句指新改动的位置。由 (1)、(4)，全段内荷总变差 $O(\epsilon)$，贴面深度沿删减下降，沿回填只乘固定倍。穿根系数 (2) 的改动区在大面单位下半宽 $6/32<1/4$。该式原文用 $1/8$，此处在其证明中只对 $i\in Q_{1/8}$（小面单位）作平均，所有改动点在大面中央 $1/4$ 以内即可。故穿根系数全段相对只变 $o(1)$。

对小面中央 $i$，由外标分离和 (4)，在两端撤去 $a_F|_{P_*}$ 的影响只需 $O(\epsilon)$ 相对误差，因 $D_j\log H_i\lesssim H_j$ 对所有这些外点。撤去各自回填的 $\epsilon$ 以内 $b$ 同样如此，由 (1)。因此
$$
   \frac{H_i(v_*-a|_{P_*}+r(a)b)}{H_i(v_*')}
         =(1+O(\epsilon))\frac{H_i(v_*-a_N)}{H_i(v_*)}.
$$
比较 $\alpha_a(b)$ 时所需的分母是对中央导数在 $b$ 上的积分，不能假定上式右端逐点接近一。实际由补偿 (5) 有
$$
           \int [H_i(v_*)-H_i(v_*-a|_{P_*})]\,db(i)
                                \lesssim\epsilon .
$$
两端的 $D_b J$ 都 $\asymp1$，而中央穿根系数有固定上盖及正下盖，故该分母也只改 $1+o(1)$ 倍。合并 (3) 即证 (2)。

## 回填长度的增量

若 $a+c\le f$ 且 $c$ 支于中央，$\alpha(a+c)=o(d_b)$，则
$$
  \boxed{\quad
    d_b[r(a+c)-r(a)]
      =(1+o(1))\int_0^1\!\int\alpha(i)
          \frac{H_i(v_*-a_N-y c)}{H_i(v_*)}\,dc(i)\,dy .
       \quad}                                                       \tag{5}
$$
逐行隐微分 $r(a+y c)$ 的导数为 $\alpha_{a+y c}(c)/\alpha_{a+y c}(b)$，沿 $y$ 积分即可。在 $\alpha(c)$ 比 $\alpha(a)$ 小任意倍时仍读增量本身的相对误差。特别 $a$ 和 $c$ 支撑相距固定正数时
$$
          r(a+c)-r(a)=(1+o(1))r(c) .                               \tag{6}
$$
只要在 (5) 的内表对分离方向用 (4) 的变差上盖。若该距离为 $\Delta\to0$，同样可用 $g_\Delta\alpha(a)/d_b\to0$，由 $D_j\log H_i\lesssim g_\Delta H_j$。
