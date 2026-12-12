# 用一枚立方的硬钉磁荷定标

沿用 t13v 的[同尺寸全正立方](../../20261211-ising-kac-fold/extremal/capacity.md)、[正源有序替换](../defect/order.md)和[强度积分与高阶接触](touch.md)。下述推导不预设尺度律。主要点是只要一枚场同时最大化全部硬钉比，那枚场就有尺度律，且全部切线都共享一个单立方容量幂。再比较一枚固定软场读数即可得到 C。

## 归一化及结论

$B$ 为中心在原点的单位坐标立方。对实际场 $X$ 记 $C_X(D)$ 为 $D$ 上全正硬钉磁荷，$D$ 遍历有限枚等边长、顶点有理、两两有正距的坐标立方之非空并集。集合之间的尺寸不必相同。取
$$
                   Z=C_X(B)X,\qquad C_Z(B)=1 .
$$
因为 $C_{cX}(D)=c^{-1}C_X(D)$，所得紧族 $\mathcal B$ 与初始场单位无关。按[固定图样连续性](../../20261211-ising-kac-fold/extremal/dichotomy.md)也可用实顶点。写 $Q_Z$ 为[实源磁荷](../transport/charge.md)。

固定任一非零非负光滑紧支窗 $v$，记 $S_Z=\int_1^2 Q_Z(tv)\,dt/t$。若 $W\in\mathcal B$ 满足
$$
            C_Z(D)\le C_W(D)
                 \qquad (Z\in\mathcal B,\ D\text{ 任意}),           \tag{1}
$$
则存在 $1/2<\Delta<3/4$，使
$$
     C_Z(rB)=r^\Delta\quad(Z\in\mathcal B,\ r>0),\qquad
               r^\Delta W(r\,\cdot)\ \stackrel{\rm law}=W .          \tag{2}
$$
而且
$$
             Q_Z(f)\le Q_W(f)\qquad
                     (Z\in\mathcal B,\ f\ge0\text{ 光滑紧支}).       \tag{3}
$$
(1) 还给 $W$ 的唯一性。只取共同最小点时，下文的排除上折角不直接适用。

**整场判据。** 写
$$
            S_Z=\int_1^2 Q_Z(tv)\frac{dt}{t},\qquad
                       J_Z(D)=C_Z(D)-S_Z .
$$
以下三项等价。

* Comparator C。
* 存在满足 (1) 且 $S_W=\min_{Z\in\mathcal B} S_Z$ 的 $W$。
* 存在一枚同时最大化所有 $J_Z(D)$ 的 $W$。允许把 $D$ 限制成 $B$ 以及任一单份图样的任意多枚充分远的平移副本之并。

对任一单份图样，如 $C_W(D)<C_Z(D)$，用[硬钉可加性](../../20261211-ising-kac-fold/extremal/capacity.md)将 $n$ 份放得足够远后，两个总容量之差超过 $|S_W-S_Z|$，故第三项给 (1)。只用 $D=B$ 再得第二项的软场次序。反过来，第二项与 (3) 给 $S_W=S_Z$。这时[高阶接触稿 (2)–(5)](touch.md)直接给 $Z=W$。该处只用积分相同和有序，积分的具体公共数值不参与证明。第一项显然推出第三项。由同一证明，若只知 (1)，则 $S_W$ 已是严格最大值，除 $W$ 外每枚场都给严格较小的 $S$。
## 最大点的伸缩

设 $b_Z(t)=C_Z(e^t B)$，$S_t^*Z=b_Z(t)Z(e^t\,\cdot)$。后者属于 $\mathcal B$，且 $S_t^*$ 为双射。由缩放和单位换算，
$$
    C_{S_t^* Z}(D)=C_Z(e^tD)/b_Z(t),\qquad
    b_Z(t+s)=b_Z(t)b_{S_t^*Z}(s).                                    \tag{4}
$$
可以先对有理放大倍数写，再用连续性。对固定 $W$ 和 $D$，由 (1) 对 $S_t^*W$ 应用，
$$
        -\log b_W(-t)
          \le\log C_W(e^{u+t}D)-\log C_W(e^uD)
          \le\log b_W(t) .                                           \tag{5}
$$
上界只把 $D$ 换成 $e^uD$，下界将 $t$ 换成 $-t$。

对 $D=B$，(5) 上界是 $b_W(t+u)\le b_W(t)b_W(u)$。由[长方盒分坐标凹性与对角折角](box-slope.md)，必有 $b_W(t)=e^{\Delta t}$。故 (5) 两端相同，给出 $C_W(e^uD)=e^{\Delta u}C_W(D)$。由 (4) 和[硬钉识别](../../20261211-ising-kac-fold/extremal/capacity.md)，$S_u^* W=W$。单立方双侧滑动幂给出 $\Delta$ 的范围。

对任意 $Z$，由 (1) 得 $b_Z(t)\le e^{\Delta t}$。另一方面 $b_Z(t)b_{S_t^* Z}(-t)=1$，故必处处取等。这给 (2)。现在用共同的 $C_Z(lB)=l^\Delta$ 作微小块，在任意固定非负源 $f$ 内按 t13v [同尺寸稿 (7)](../../20261211-ising-kac-fold/extremal/capacity.md)取同一张逐渐变细的立方表。该稿的软源夹逼对两场用的是同一质量，故表的两份硬钉磁荷分别趋于 $Q_Z(f),Q_W(f)$。将 (1) 施加到整表再送极限得 (3)。整个过程不要求 $Z$ 自身已有尺度律。

## 两枚小立方给出的反向二点序

在 (1) 下，尽管全部硬钉磁荷在 $W$ 最大，零场磁二点在 $W$ 最小。确实，令 $D_{\delta,x}=\delta B\cup(x+\delta B)$，$x\ne0$ 固定。按[两团相对合并 (2)](../defect/merge.md)，先取各自格极限，再送 $\delta\downarrow0$，得
$$
 \frac{2\delta^\Delta-C_Z(D_{\delta,x})}{2\delta^{3\Delta}}
       =K_Z(x)\big(1+O((\delta/|x|)^\eta)\big).
$$
两枚单立方的磁荷严格同为 $\delta^\Delta$ 用了 (2)。因而对全部 $Z$，
$$
              K_Z(x)\ge K_W(x)=K_W(e_1)|x|^{-2\Delta}.
$$
还有 $K_Z(x)\le C |x|^{-2\Delta}$，因为 $S_t^* Z=e^{\Delta t}Z(e^t\,\cdot)$ 留在紧族，单位距二点一致有界。若一枚处处正参考窗的方差在这个单位下相同，前一不等式逐点取等，仍需另证整场一致。此处不能把原题参考窗定标时的等方差搬到立方定标中。

## 另一种单侧假设

若只有共同最小点 $W$，但另知 $S_W$ 同时最大，也足够。此时 (5) 两端的不等号反向。以 $v_t(x)=e^{-3t}v(e^{-t}x)$ 取 $d(t)$ 为零点附近的正解
$$
       S_{d(t)W(e^t\,\cdot)}
           =\int_1^2\frac{Q_W(u d(t)v_t)}{u d(t)}\,du=S_W ,
            \qquad d(0)=1.
$$
它在零点可微。固定支撑盒内的磁荷一次范数与指数矩给参数可微性。对每个非零非负窗 $h$，$Q_W(rh)$ 凹、实解析、有界且零处斜率严格正，故 $Q_W(rh)/r$ 的导数在 $r>0$ 严格负。若取零，割线和切线重合会迫使在一段区间内仿射。应用隐函数定理即可。

由 $S_W$ 最大，$b_W(t)\ge d(t)$。把反向的 (5) 两端换为 $-\log d(-t)$ 和 $\log d(t)$，得到中间差对 $t$ 在零点的导数恒为 $d'(0)$，对所有 $u,D$ 同一。故 $W$ 有尺度律，再用逆向放大和共同小块替换得到 (2) 及 (3) 的反向式。同样有 $S_Z=S_W$，由高阶接触得 C。

在 (1) 的共同最大点假设下，可把额外的软场比较换成[一列指定等大硬钉的振荡 (2)](cube-test.md)。这两种情形的共同极值仍待证明。
