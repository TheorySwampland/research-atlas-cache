# 幂律二点与全体磁窗的四阶缺口

在[四点下降稿](majority-drop.md)的幂律情形去掉对数损失。再对四个变量积分，常数可对所有测试窗一致。设一枚实际欧氏切线 $X$ 换单位后满足
$$
       K(x,y)=|x-y|^{-p},\qquad p=1+\eta,\quad 0\le\eta<1.
$$
不预设整场伸缩协变、反演或跨格距唯一性。以下证明只需互异处四点核二次连续可微、任意面反射正性、二至六阶的 Wick 上盖、四点 GKS 下盖及[四点换源上盖](../../20261211-tangent-uniqueness/rigidity/coulomb.md)。实际切线的离对角正则性可用[间隙解析与转角](majority-drop.md#互异处的共同解析半径)，各阶矩测度没有对角质量。

**结论。** 有与窗和指数无关的常数 $C$，对任意四枚实 Schwartz 窗，
$$
 \boxed{\qquad
   |\kappa_4(X(f_1),X(f_2),X(f_3),X(f_4))|
       \le C\sqrt\eta\prod_{i=1}^4 \|X(|f_i|)\|_2 .
       \qquad}                                                     \tag{1}
$$
绝对值窗的二范数按二点核积分理解。在 $E X(f)^2=1$ 的非负窗上，
$$
         0\le 3-E X(f)^4\le C\sqrt\eta .
$$
在规则四面体上同样有 $0\le1-Q\le C\sqrt\eta$，$Q$ 表四点核除以三个 Wick 配对之和。证明用构形空间的正比较函数。在任何四点构形中只需找到一枚同时满足两种估计的顶点。不必把单点严格分开的平面推到退化构形上。

## 比较函数

四个互异点记为 $x_i$，写 $r_{ij}=|x_i-x_j|$、$R=\max_{i<j}r_{ij}$、$d_i=\min_{j\ne i}r_{ij}$。$U=-\kappa_4$ 是这四点的负连通核。每个配对 $P=ij|kl$ 给出 $W_P=(r_{ij}r_{kl})^{-p}$，在三个值中记最大最小为 $W_+,W_-$。已有 $0\le U\le 2W_-$。定义
$$
        B_P=W_P^{1/2}\prod_{P'\ne P}W_{P'}^{1/4},\qquad
        B=\sum_P B_P.
$$
于是
$$
        \sqrt{W_+W_-}\le B\le3W_+ .
$$
每个 $B_P$ 可写为 $\prod_{i<j}r_{ij}^{-a_{ij}}$，其中配内 $a_{ij}=p/2$，其余 $a_{ij}=p/4$，每点相连的指数和为 $p$。

另对每个点定义其余三点的重心 $z_i$ 及
$$
        H_i=|x_i-z_i|,\qquad
        D_i=\left(\sum_{j<k,\ j,k\ne i} r_{jk}^2\right)^{1/2}.
$$
取充分大的固定 $L$，以及光滑非负函数 $\psi$，在 $[0,L]$ 为零，在 $[2L,\infty)$ 等于 $t^{1/4}$。令
$$
       F=1+\epsilon\sum_i\psi(H_i/D_i),\qquad V=B F.                \tag{2}
$$
其中 $\epsilon>0$ 取足够小的固定数。$V$ 齐次次数 $-2p$，$F$ 处理三点相对靠拢而一个点孤立的情形。

**关键估计。** 存在固定 $\eta_0>0$，若 $0\le\eta\le\eta_0$，每个构形都可选一个 $i$ 使
$$
  \Delta_i V\le -c V/d_i^2,\qquad
  |\nabla_i V|\le C V/d_i,\qquad
  |\Delta_i U|\le C\sqrt\eta\, B/d_i^2 .                           \tag{3}
$$
下面对三个不等式使用同一顶点。先以 $R$ 为长度单位讲几何，涉及 $U$ 的估计只用幂律二点在该单位下的表达式。把场与坐标同时重标为 $R^{p/2}X(R\cdot)$ 保持所用上盖和反射正性，并不要求两场同律。

## 选择顶点与比较函数的拉普拉斯

固定 $P$，令 $v_j=(x_i-x_j)/r_{ij}^2$。由 $|\sum a_{ij}v_j|^2$ 的加权方差分解，
$$
 \frac{\Delta_i B_P}{B_P}
  =(p-1)\sum_{j\ne i}\frac{a_{ij}}{r_{ij}^2}
   -\sum_{j<k,\ j,k\ne i}
           a_{ij}a_{ik}\frac{r_{jk}^2}{r_{ij}^2 r_{ik}^2}.         \tag{4}
$$
这里用到三维的 $\Delta\log|x|=|x|^{-2}$ 和 $|v_j-v_k|=r_{jk}/(r_{ij}r_{ik})$。总有 $|\nabla_i B_P|\le p B_P/d_i$。

若 $R=1$ 且所有 $H_i/D_i\le 2L$，则 $D_i\ge c_L$。因为 $D_i<1/2$ 时至少有一条从 $i$ 发出的边长一，$H_i\ge1-D_i$。对每个 $i$ 取 $j$ 为其最近点，再取 $k$ 使 $r_{jk}\ge c'_L$，(4) 中的负项至少付出 $c''_L/d_i^2$。在此区间 $F$ 的一、二阶导数至多 $C_L\epsilon$。先定 $L$，再令 $\epsilon,\eta_0$ 足够小，(3) 前两项在每个 $i$ 都成立。

此时取一个单位方向，使每条边在其上的投影绝对值至少为边长的固定比例 $\delta$。例如对球面均匀方向去掉六个宽度为 $2\delta$ 的赤道带即可。选该投影最前、最后两个点中 $d_i$ 较大的一枚。相应有向单位向量 $n$ 满足
$$
            n\cdot(x_i-x_j)\ge\delta r_{ij}\quad(j\ne i).          \tag{5}
$$
若 $d_i<\delta/4$，两个极端点必须各有一名不同的近邻，因两极端点距离至少为 $\delta$。其结果是两对近点，另一对内的距离不大于 $d_i$，两对之间所有距离至少 $\delta/2$。

若 $H_i/D_i>2L$，这个 $i$ 唯一。$D_i<1/(2L)$，$H_i,d_i\asymp1$，其它三个比值都小于 $L$。此时选此 $i$，沿 $x_i-z_i$ 就有 (5)。对 $\alpha=1/4$，$Z=(H_i/D_i)^\alpha$，有
$$
      \nabla_i\log B_P
       =-p\,\frac{x_i-z_i}{H_i^2}+O(D_i/H_i^2),
 \qquad
      \frac{\Delta_i Z+2\nabla_i\log B_P\cdot\nabla_i Z}{Z}
       =\frac{\alpha(\alpha+1-2p)+O(1/L)}{H_i^2}.
$$
先固定 $L$ 使右边严格负。$F=1+\epsilon Z$，其相对导数为 $O(1/d_i)$，而 (4) 右端至多 $C\eta/d_i^2$。固定 $\epsilon$ 后再缩小 $\eta_0$，因 $\epsilon Z/(1+\epsilon Z)$ 有正下界，(3) 前两项成立。

## 反射前先减掉短对均值

选定的 $i$ 满足 (5)。在 $n\cdot(x_i-z)=\delta d_i/2$ 处作镜面，反射点用横线表示。$i$ 到镜面的距离是固定倍 $d_i$，其余 $j$ 的镜距至少为 $\delta r_{ij}/2$。同侧不同点和彼此镜像的距离不小于原距离。由[点拉普拉斯的反射范数](majority-drop.md#径向二点的导数)，
$$
           \|\Delta X_i\|_{\rm refl}
                  \le C\sqrt\eta\,d_i^{-p/2-2}.                    \tag{6}
$$
下文的点插入均先涂抹再缩小，反射配对始终在互异处。

在其余三点中把最近的两枚记作 $k,l$，剩下的点为 $j$。取
$$
                Y=(X_k X_l-K_{kl})X_j,\qquad K_{kl}=r_{kl}^{-p}.
$$
由 Wick 六点上盖和 $E[X_kX_lX_jX_{\bar j}]\ge K_{kl}K_{j\bar j}$，可得
$$
     \|Y\|_{\rm refl}^2
       \le \sum_{\text{其余十四个配对}}\ \prod_{ab}K_{ab}.          \tag{7}
$$
确实展开反射内积，两个负项各至多 $-K_{kl}^2 K_{j\bar j}$，补回一次同样的正项，恰好从十五项的 Wick 上盖里消去了 $kl|\bar k\bar l|j\bar j$。同时
$$
 |\Delta_i U|\le \|\Delta X_i\|_{\rm refl}\|Y\|_{\rm refl}
           +|\Delta_i K_{ik}|K_{jl}+|\Delta_i K_{il}|K_{jk}.       \tag{8}
$$
若不在反射前作这次中心化，另一边的短对可能带来比 $B$ 高一整阶的奇性。


分两种情况估计 (7)–(8)，仍取 $R=1$。

* 若 $d_i\ge\delta/4$，所有跨镜腿均为 $O(1)$。令 $s=r_{kl}$，$t$ 为另三点的直径。它们余下两条边都至少 $t/2$。在 (7) 中，除全跨镜的配对外，每一侧各有一对内腿。两侧内腿不能同时是各自删掉的那条短对，故 $\|Y\|_{\rm refl}^2\le C(st)^{-p}$。式 (8) 后两项共至多 $C\eta t^{-p}$。又 $W_+\asymp s^{-p}, W_-\asymp t^{-p}$，所以 $B\gtrsim(st)^{-p/2}$。
* 若 $d_i<\delta/4$，由顶点的选法，$r_{ij}=d_i$，$s=r_{kl}\le d_i$，两对交叉边都有固定正下界。在跨镜腿里只有 $j\bar j$ 可能交出 $C d_i^{-p}$，其余都是 $O(1)$。若配对含 $j\bar j$，另外两条腿要么都跨镜，要么正是 (7) 已去掉的项。若不含 $j\bar j$，至多一条内腿交出 $C s^{-p}$。故 $\|Y\|_{\rm refl}^2\le C(d_i^{-p}+s^{-p})\le C' s^{-p}$。式 (8) 后两项为 $O(\eta)$。又 $W_+\asymp (d_i s)^{-p}, W_-\asymp1$，所以 $B\gtrsim(d_i s)^{-p/2}$。

两种情形代回 (6)–(8) 即得 (3) 第三项。由次数还原任意 $R$。

## 在构形空间取最大值

不用假定 $U$ 齐次。置 $S=(\sum_{i<j} r_{ij}^2)^{1/2}$，给 $V$ 乘以
$$
                      P_\nu(S)=(S^\nu+S^{-\nu})/2.
$$
$P_\nu\ge1$，其对任一点的一、二阶导数除以本身分别为 $O(\nu/R)$ 和 $O(\nu/R^2)$，这里 $0<\nu\le1$。故对充分小的 $\nu$，(3) 中选出的点仍有 $\Delta_i(V P_\nu)\le -c V P_\nu/(2d_i^2)$。

若 $U$ 不恒零，$U/(VP_\nu)$ 必在某个互异构形取到正最大值。的确
$$
              0\le\frac{U}{VP_\nu}
                       \le \frac{2}{F P_\nu}\sqrt{W_-/W_+}.
$$
直径到零或无穷远时由 $P_\nu$ 排除。固定一枚点在原点并沿收敛子列检查碰撞。如果三枚点汇集，$F$ 趋于无穷。否则只有一对或互离的两对汇集，$W_+$ 趋于无穷而 $W_-$ 有界。该比值总可延为零。平移不变性保证固定一枚点得到的仍是全空间最大值，允许对任一顶点作局部变化。

记最大值为 $M$。在该点对 $U-M V P_\nu$ 取 (3) 的拉普拉斯，
$$
    -C\sqrt\eta\,B/d_i^2\le\Delta_i U
             \le M\Delta_i(VP_\nu)\le -c M V P_\nu/(2d_i^2).
$$
故 $M\le C'\sqrt{\eta}$，令 $\nu\downarrow0$ 得
$$
                    0\le U\le C\sqrt\eta\, B F .                    \tag{9}
$$
对 $\eta\ge\eta_0$，直接用 $U\le2W_-$，调大常数即可。此式已给任意紧的互异构形集上的点态上盖。

## 去掉测试窗的形状常数

写 $\mu_i(dx)=|f_i(x)|\,dx$，$E_i=\iint |x-y|^{-p}\,d\mu_i(x)d\mu_i(y)$。每个 $W_P$ 对四测度的乘积积分至多 $\prod_i E_i^{1/2}$，由二点型的 Cauchy 不等式。$B\le3W_+$，故只需估计额外因子 $\psi(H_i/D_i)$ 乘上任一 $W_P$。设配对为 $ij|kl$。在该因子非零处，
$$
                 r_{ij}\asymp H_i\gg D_i,\quad
                 r_{ik}\asymp H_i,\quad r_{jk}\le D_i.
$$
固定 $x_k,x_l$，将 $D_i$ 和 $H_i$ 分入 $[a,2a)$ 和 $[b,2b)$，其中 $a,b$ 遍历全部正的二幂，$a\le b$。保留 $K_{kl}$ 不动，对 $x_i,x_j$ 的其余积分由
$$
  C \sum_{a\le b} b^{-p}(b/a)^{1/4}
       \mu_i(B(x_k,Cb))\,\mu_j(B(x_k,Ca))
   = C\sum_{a\le b}(a/b)^{p/2-1/4}\,A_i(b)A_j(a)                    \tag{10}
$$
上盖，$A_j(a)=a^{-p/2}\mu_j(B(x_k,Ca))$。对任意中心和 $1\le p<2$，
$$
        \sum_{a\in2^\mathbb Z} A_j(a)^2\le C' E_j .
$$
这是把平方写成两份积分。两点都在该球内时 $a\ge |x-y|/(2C)$，对 $a^{-p}$ 求和即可。式 (10) 按 $b/a$ 分组，每组用 Cauchy，不同组以至少 $1/4$ 的幂次几何收敛。所得上界 $C\sqrt{E_i E_j}$ 与 $x_k,x_l$ 无关。最后对 $K_{kl}$ 积分便得 (1)。

因而对任一满足幂律二点的实际欧氏切线，在任一非负窗上的标准化第四累积量都强制
$$
     \boxed{\quad
          \eta\ \ge\
           c\left(3-\frac{E X(f)^4}{(E X(f)^2)^2}\right)^2 .
          \quad}                                                   \tag{11}
$$
该常数未作数值优化。若所有格距的单位场唯一，二点幂律和 Ising I 的严格四阶见证落在同一场上，(11) 适用于该场。对一般切线不预设幂律时，仍用[四点下降稿 (1)](majority-drop.md)的有限尺度版本。本页没有证明 C。
