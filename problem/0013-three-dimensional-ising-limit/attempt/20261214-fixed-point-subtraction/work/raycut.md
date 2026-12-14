# 截锥上沿一个发生方向剪下整段未来

这是[局部改动 (1)–(5)](tile.md)和[三个角 (1)](threecorner.md)的后果。仍采用各自的全部候选前件。用 $ds\,dv-dx^2$，锥顶在原点，置
$$
 \begin{aligned}
           w&=v-x^2/s,\\
 C_a&=\{0<s<a,\quad w>0\},\\
 T(a,b)&=\{0<s<a,\quad 0<w<b\}\qquad(a,b>0).
 \end{aligned}
$$
$T(a,b)$ 是从 $C_a$ 剪去点 $(s,v,x)=(0,b,0)$ 的闭未来所得。这一点在锥的一条发生线上。剪掉的时空部分有内部。$\mathcal M$ 始终按真实内菱形生成。

**结论。** 对题定原格的任一[长时间经验极限](equalrate.md)几乎处处的实际切线，在该切线本身上有
$$
       \boxed{\qquad
        \mathcal M(T(a,b))=\mathcal M(C_a)
                                \qquad\text{全部 }a,b>0 .
       \qquad}                                                       \tag{1}
$$
证明只在截锥上处理这条指定方向。这里没有使用圆盘反演，亦未推断任意闭有界锥面轮廓都可去掉任何一个角方向。

## 1　三份极限

先取 $a=2R,\ b=a$，选[局部改动稿](tile.md)允许的好半径。再去掉使 $M(a)=\mathcal M(T(a,a))$ 不等于右交的半径，至多可数，由[递增族右跳][dual]。取该稿在步界 $p$ 处的静止系。上侧剖面写 $g$，下侧剖面写 $k$。有
$$
      g(x)\to g_0(x)=x^2/a,\qquad |g(x)|\le C_a(1+x^2)
                                                  \quad(x\in\mathbb R).
$$
事实上在整个首段的上边横区间，平均轨迹给 $x^2/(a+d)$，高度误差至多 $C h^2/a$，$d=a\epsilon/(2(1-\epsilon))$。其余部分到新横原点距离至少 $c l$。在该静止系中 $|b_{\rm 旋}|\le C L/a,\ |c_{\rm 移}|\le C L^2/a$，$L=4l$。两端无穷尾的上边高度为仿射函数，故也有这个二次上盖。由[剖面酉 (1)–(2)][profile]和[磁网识别][real]，$P,Q$ 的模酉分别强收敛到
$$
                \mathcal M(C_a)',\qquad \mathcal M(W_{g_0+f})'
$$
的模酉。$W_{g_0}=C_a$ 按横向二次优化即得。另因剖面酉及伴随强收敛，极限 $P_*$ 的有界元可由 $P$ 等范数强星逼近。

首段 $A$ 的模酉强收敛到 $M(a)$ 的模酉。先给下盖。极端速度下的第 $p'$ 只盘正是
$$
  (s,v,x)\longmapsto (s,v+2z x+z^2s,x+zs),\qquad z=p'/R
$$
作用在 $D=\{0<s<a,\ x^2/s<v<a-x^2/(a-s)\}$ 所得。它们的开并恰为 $T(a,a)$。事实上保持 $w$，对任一点取 $z=x/s$ 即可。任一给定的有限 $p'$ 在选中步界的相对区间内最终可用，标架收敛。故 $T(a,a)$ 内每枚紧含的小菱形最终都被 $A$ 覆盖，使用有限子覆盖和加性。

上盖要对整份有界但增长的 $A$ 成立。将**第一段的同号步**向两端无限延拓，原首段开域含于每份更长的同号开域，因端盘可在[共同图 (6)](ridge.md)中保留。每个点与延长的两道缝的每一点严格类空。两条无限缝在各自横坐标上的高度分别在
$$
           \frac{x^2}{a+d}\pm e,\qquad a+\frac{x^2}{d}\pm e,
                            \qquad e=C h^2/a
$$
之内，因为每步在其初系中的高度误差不随标架改变。任一内点 $0<s<a$，故对全部缝点取上、下包络得
$$
             x^2/(s+d)-e\ \le v\le\ a+x^2/(s+d)+e .
$$
作趋于恒等的平移 $(s,v)\mapsto(s+d,v+2e)$ 后，整份 $A$ 含于 $T(a+d+4e,a+d+4e)$。由右连续半径与[模图收敛][domain]，结合下盖得所需极限。因此 $PX_*=A'$ 的模酉也有强极限。

最后，$QX_*$ 的共同外部可以用静止盘中一枚固定小菱形。确实原中央 $D$ 在首段中，故与 $X_*$ 对易。在 $s=v=a/2,\ x=0$ 附近，收紧上缝 $a/16$ 后仍有严格余量。为处理远端非抛物线部分，注意全轨迹上缝的二阶导上界
$$
                 g''\le 2/a
$$
由[扫盘 (4)](ridge.md)及速度严格小于 $1/R$ 得到，负速度也满足。在中央步界 $g(0)=g'(0)=0$，所以 $g(x)\le x^2/a$ 全域成立。故该固定小菱形与 $Q$ 对易。其真空循环，均满足[三个角](threecorner.md)所需条件。$X_*$ 有内部矩阵逼近，由楔、真实臂及平面尾的分别逼近。

## 2　由群律得几何伸缩一条光向平移

写 $D_M(t)=\Delta_M^{-it}$，$H_f$ 为[平直零面][profile]的剖面荷，$P_v=H_1\ge0$ 为 $v$ 向的平移生成元。由[局部改动 (2)](tile.md)及[三个角 (1)](threecorner.md)，下式是强连续酉群，
$$
          D_{M(a)}(t)D_{C_a}(-t) D_{W_{g_0+f}}(t)
             =D_{M(a)}(t)\exp\big(i(e^{-2\pi t}-1)H_f\big).
$$
等号只用了 $C_a=W_{g_0}$ 的剖面表示。普通楔的 $D(t)$ 把 $v$ 向平移乘 $e^{2\pi t}$，所以把余项移到模酉右边给出上述符号。由乘法律，对实数 $t,r$，
$$
    \operatorname{Ad}D_{M(a)}(-r)\exp\big(i(e^{-2\pi t}-1)H_f\big)
             =\exp\big(i e^{-2\pi r}(e^{-2\pi t}-1)H_f\big).
$$
$t=0$ 附近的系数覆盖零的邻域，故适用于任意系数。取高度固定的正平台，支撑依次覆盖实线。由剖面酉强收敛即得
$$
 \boxed{\qquad
            D_{M(a)}(t) U_v(z)D_{M(a)}(-t)=U_v(e^{2\pi t}z)
                       \qquad(z,t\in\mathbb R) .
       \qquad}                                                       \tag{2}
$$
$U_v(z)=e^{izP_v}$。这里各个平台取极限前的有限轨迹可以不同，因为 $M(a)$ 相同。

## 3　从局部的短平移推到整份代数

记 $M=M(a),\ \Delta=\Delta_M,\ J=J_M,\ S=J\Delta^{1/2}$。由 (2)，当 $z\ge0$，
$$
       \Delta^{1/2} U_v(z)\xi=U_v(-z)\Delta^{1/2}\xi
                                      \quad(\xi\in\operatorname{Dom}S).
                                                                    \tag{3}
$$
确实在 $-1/2<\Im t<0$ 内，$U_v(e^{-2\pi t}z)$ 为有界全纯压缩，因为 $P_v\ge0$。将实轴恒等式
$\Delta^{it}U_v(z)\xi=U_v(e^{-2\pi t}z)\Delta^{it}\xi$
与 $\log\Delta$ 谱紧的测试配对，右端连续到下边，左端把幂移至测试上。由边界唯一性再用谱截断的核心即得 (3)，同时有域保持。

固定 $0<z<a$。选一小开菱形 $B$，使 $B$ 和 $B+z e_v$ 均紧含于 $T(a,a)$，$e_v$ 表 $v$ 正单位。对其中任意有界算子 $b$ 有
$$
    J U_v(-z)J\, b^*\Omega=S U_v(z)b\Omega=U_v(z)b^*\Omega .
$$
左式由 (3)，右式用两份真实开域的局域性和真空不动。由循环性，$J U_v(-z)J=U_v(z)$，由平移群律延至所有 $z$。故 $S U_v(z)\xi=U_v(z)S\xi$ 在 (3) 同样的范围和域上成立。

还须从 Tomita 图回到代数，不能只对单个实场波下结论。给 $O\Subset T(a,a)$ 中的任意有界局域算子 $A$，仍取 $0<z<a$，置 $A_z=U_v(z)A U_v(-z)$。选开菱形 $G$，让 $G,G-z e_v$ 均在 $T(a,a)$ 并使 $G$ 与 $O+z e_v$ 类空。可固定 $s=s_0\in(0,a)$ 小于 $\overline O$ 上 $s$ 的最小值，取 $w\in(z,a)$，再使 $|x|$ 充分大。此时 $v=w+x^2/s_0$ 很大而 $s$ 较小，所有要求都有开余量。

对 $B\in\mathcal M(G)$，由 $U_v(-z) B U_v(z)\in M$ 以及上一段，有
$$
               S(A_z B\Omega)=B^* A_z^*\Omega .
$$
取任意 $Y\in M'$，用 $S^*Y^*\Omega=Y\Omega$ 的配对，得
$$
             \langle\Omega,A_z B Y\Omega\rangle
                           =\langle\Omega,Y A_z B\Omega\rangle .
$$
$B$ 与 $A_z,Y$ 都对易，故 $\langle\Omega,[A_z,Y]B\Omega\rangle=0$。由 $G$ 的循环性先得 $[A_z,Y]^*\Omega=0$，再与 $G$ 对易得 $[A_z,Y]^*=0$。于是 $A_z\in M$。

内菱形生成后，对所有 $0<z<a$ 有 $\operatorname{Ad}U_v(z)M\subset M$。迭代即适用于所有 $z\ge0$。而 $T(a,a)+z e_v$ 的开并正好为 $C_a$。加性给 $M=\mathcal M(C_a)$。

## 4　参数

对固定 $X$ 从下取好 $a_j\uparrow a$，两份开域都从下穷尽，故 $T(a,a)$ 的等号在全部 $a>0$ 成立。再作普通 Lorentz 推进，$s,v$ 互乘倒数，$w$ 与 $v$ 同倍率。由 $(\sqrt{ab},\sqrt{ab})$ 变到 $(a,b)$ 即证 (1)。

**意义和边界**　固定上缝，先前低端还可能在一条光线留下非局域限制。现在由第一段内的许多改动消去这项限制。它为将两份无限半臂的等号接到真截锥提供了上角。尚须从这些模恒等式得到圆盘或磁波的固定性，尚未处理原格均匀对数时间以外的轨道。

[dual]: ../../20261213-single-source-dynamics/work/dualdisk.md
[domain]: ../../20261211-ising-c4-02-entropy/domain.md
[profile]: ../../20261211-ising-c4-08-even-spectrum/ward/profile.md
[real]: ../../20261213-bridge-entropy/work/kkstrip.md
