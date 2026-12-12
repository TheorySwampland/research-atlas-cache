# 双法向通量在垂直镜面给出的正算子

固定一枚实际切线，真面 $P=\{x_3=0\}$，另取与它垂直的平面 $V=\{x_1=0\}$，关于后者的镜像写作 $\vartheta$，不含复共轭。以下用[弯曲稿 (5)](bend.md)的推导、c4-03 的[密度 (1)][score]、[双通量 (1)][pair]、主端的[区域相对上盖][ratio]及主端的[真面 Markov 性和传递][sharp]。不需要尺度律。

令 $K$ 是 $P\cap\{x_1>0\}$ 内有界闭圆盘或有限枚这样的圆盘的并。记 $\pi_K$ 为 $\xi=X_P$ 在片 $K$ 上的律，片上读数以支在其内部的光滑窗生成。$f$ 取实光滑面权，紧支在 $P\cap\{x_1>0\}$。若 $F$ 是片上磁窗多项式，写 $F_{\epsilon,f}$ 为各窗按图 $x\mapsto x+\epsilon f(x)e_3$ 拉回读取的同一多项式，积分使用原参数面积。令
$$
            JF=E[F\mid X_V],\qquad
            D_fF=\left.\partial_\epsilon
                             E[F_{\epsilon,f}\mid X_V]\right|_{\epsilon=0}.
$$
$D_f$ 的目标在另一张面的二次空间中。$\vartheta g$ 表权的反射，$C=C_{33}$ 仍指水平真面的双法向通量。内积第一槽线性。

## 正性与严格性

导数在二次中存在，并有
$$
 \boxed{\displaystyle
   \langle D_f F,D_g G\rangle
                  =2E\left[C(f,\vartheta g) F\,\overline{\vartheta G}\right].}
                                                                    \tag{1}
$$
$D_f$ 从多项式唯一延拓为 $L^2(\pi_K)\to L^2(X_V)$ 的 Schatten 四阶算子，延拓后 (1) 仍成立。具体有
$$
            \|D_f\|_{\mathfrak S_4}^2
                       \le C_K\|C(f,\vartheta f)\|_{L^2(\xi)} .       \tag{2}
$$
对一般二次读数，$D_f$ 在这里由该延拓定义，不要求弯曲图上的同一个任意可测函数可以对参数求导。若 $f=1$ 于 $K$ 的邻域，则
$$
 \boxed{\quad
       D_f F=\partial_3 JF,\qquad
       2 E[C(f,\vartheta f)F\,\overline{\vartheta F}]
                    =\|\partial_3 JF\|_2^2 ,
           \qquad \ker D_f=\{\text{常数}\} .\quad}                  \tag{3}
$$
这里 $\partial_3$ 是在 $V$ 上平移读数的生成元。(1) 的正性来自镜像两侧共同的法向位移。$C(f,\vartheta f)$ 作为普通真面随机变量仍中心化，(3) 不给出它与任意非负读数配对的符号。

## 混合导数

记 $J_f(\epsilon)F=E[F_{\epsilon,f}\mid X_V]$。两片始终在 $V$ 的不同侧，故
$$
          \langle J_f(\epsilon)F,J_g(\eta)G\rangle
                        =E[F_{\epsilon,f}\,\overline{\vartheta G_{\eta,g}}] .
                                                                    \tag{4}
$$
对磁多项式，两参数的混合二阶导数在零附近连续，证明同[弯曲稿碰撞带](bend.md)。确切说，这里有两片互隔的图，片内参数映射始终双向 Lipschitz。两份速度在整个有限点集上分别有统一 Lipschitz 上盖，因为跨片有固定正间距。取该稿 (5) 的嵌套平移分解分别用于两份速度即可，混合加速度为零。取 $f=g,F=G$，由两份差商的内积为 (4) 的混合差商，得强 Cauchy。一般的两份算子可用同样的差商计算内积。

在 (4) 的混合导数中，只出现不同片上的两个磁点各一次法向导数。按[密度 (1)][score]恰为 (1) 右侧。没有同一磁点的二阶接触，也不需对 $C$ 的对角权取极限。用 $K$ 稍大的开集即可处理 $f,g$ 在片内任意变化的情形。

## 二次延拓

记 $\rho$ 为 $(\xi_K,\vartheta\xi_{\vartheta K})$ 的联合律关于 $\pi_K\otimes\pi_K$ 的密度，$\rho\le C_K$ 由[分离相对密度][ratio]给出。将 $C(f,\vartheta g)$ 先条件到同一对片并乘 $2\rho$，得核 $T_{f,g}$，于是
$$
     \|T_{f,g}\|_{L^2(\pi_K\otimes\pi_K)}^2
                       \le 4 C_K E|C(f,\vartheta g)|^2 .
$$
故 (1) 在片上的两份二次范数下连续。取两端相同先得 $D_f$ 有界，再由多项式稠密性延拓。$D_f^* D_f$ 的积分核按 (1) 就是上述核，第一槽约定至多改变变量顺序。Hilbert–Schmidt 范数即为 (2) 左侧，证 (2)。特别 $D_f$ 紧。由定义若 $f=0$ 于某个子片邻域，则 $D_f$ 在该子片的全部二次读数上为零。

## 同一平移方向没有额外核

若 $f=1$ 于 $K$ 邻域，图上的读数只是共同法向平移。平移保持 $V$ 本身，故 $J_f(\epsilon)F$ 是 $JF$ 作为 $V$ 上变量的同一平移。由生成元闭性、$J$ 有界及 (2) 得一般二次读数的 (3) 第一式。

若 $\partial_3 JF=0$，则 $JF$ 在第三方向平移不动，由[混合性][base]为常数。在该方向上只需先对固定局部有界读数使用混合，再用二次稠密性。减去均值，以下设 $JF=0$。对任一只读 $\{x_3>0\}$ 内紧集的有界读数 $G$，写 $\tau_a$ 为沿第一轴的平移。对充分负的 $a$，$\tau_aG$ 支在 $V$ 左侧，故由 $JF=0$ 得 $E[F\,\tau_aG]=0$。

该函数在所有实 $a$ 上实解析。确实在 $P$ 以上选一枚间距 $s>0$ 的平行面，仍在 $G$ 以下。按水平面的传递，该函数是 $F$ 与 $e^{-s A} e^{iaP_1}u$ 的配对，$u$ 是在上面预测后移回底面的同一二次向量。这里 $A$ 为真实水平面的能量，$P_1$ 为第一方向动量。由[真实面能量与动量上盖][energy]的 $|P_1|\le A$，在 $|\operatorname{Im}a|<s$ 全纯。故在 $a=0$ 也为零。可取 $G$ 为任意正高度面上的紧支有界连续磁柱函数，令该高度趋零，得 $F$ 与整张 $P$ 上的稠密族正交，故 $F=0$。这也证明 $J$ 在片上二次空间单射。常数确实被 $D_f$ 消去，证 (3)。

(3) 可给每枚固定读数的严格正性，但由紧性不能给整个零均值无限维空间的统一正下盖。尤其尚不能把另一枚应力迹的全平面预测写成 (1) 中具有确定正号的反射乘积和。

[score]: ../../../20261211-ising-c4-03-even-channel/plane/score.md
[pair]: ../../../20261211-ising-c4-03-even-channel/plane/pair.md
[base]: ../../../20261211-conformal-locality/field/base.md#任意局部函数
[ratio]: ../../fk/subplane.md#两个条件比较
[sharp]: ../../fk/sharp.md
[energy]: ../../fk/single.md
