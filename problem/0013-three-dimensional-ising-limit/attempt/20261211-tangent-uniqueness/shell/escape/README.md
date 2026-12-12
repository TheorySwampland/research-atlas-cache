# 任意晚时刻的偏差方向和速度方向

**前提。** 假定所有实际磁切线各有尺度律，在一条 $X$ 的相对邻域内维数三翻号偶标量空间 $M_Z$ 的重数恒定。
取 $m=\dim M_X>0$。
用 $m$ 个固定分离磁矩的实线性组合 $F$，使割线映射 $B_X$ 给 $M_X$ 的等距坐标。
$t$ 是观察半径的自然对数，$p(t)$ 是双窗定标原格的这组坐标。
$H(t)$ 是共形端[相邻原格稿](../../../20261211-conformal-locality/choice/drift/normal/window.md)的迹范数指数加权上盖。
以下推导采用其[二次公式](../../../20261211-conformal-locality/choice/beta/step.md)等全部候选输入，未独立核验。

## 结论

沿任意 $t\to\infty$、原格场律与参照切线 $Z$ 均趋于 $X$ 的列，记 $y=p(t)-F(Z)$，$r=|y|$。
取 $y/r\to\xi$，$\tau=\log2$。

* [非抛物尺度](cone.md)若 $tr\to\infty$，则 $C_X(\xi,\xi,\cdot)=0$，并有 $H(t)=o(r^2)$。
    若仅 $t^3r^2\to\infty$，仍有 $C_X(\xi,\xi,\xi)\le0$，等号须有 $C_X(\xi,\xi,\cdot)=0$。
* [速度方向](direction.md)另假设 $tr/(1+|\log r|)\to\infty$ 且 $(r^8+t^{-3})/H(t)\to0$。
    此时 $\Delta p=p(t+\tau)-p(t)$ 最终非零，每个 $\Delta p/|\Delta p|\to\eta$ 都满足 $C_X(\xi,\eta,\cdot)=0$。
    其中速度下限已在[任意固定幂](power.md)放宽到某个固定 $N\ge8$ 有 $r^N/H(t)\to0$。
    这项另用[混合差分](../../../20261211-conformal-locality/choice/drift/normal/mixed.md)。
* [固定参照上盖](weight.md)和[实际一步](step.md)由短窗口得到所有时刻的 $H(t)=O(r^2+t^{-3})$ 及 $\Delta p=2\pi\log 2\,\mathcal C_X(y,y)+o(r^2+t^{-3})$。
    [相邻速度](acceleration.md)在上述速度假设下得到可迭代的线性递推。

这里 $C_X$ 是球面态三点型，$\mathcal C_X$ 把它的末指标按径向内积化为向量。
各项结论都允许参照随初始时刻变化，在推导每一段实际运动时固定参照。
没有假定 $Z$ 是最近切线。

## 分工和缺口

若只需要在三点型法向无奇点及内部图前提下消漂，共形端已有[多法向判据](../../../20261211-conformal-locality/choice/drift/normal/cubic.md)，包含[重数二](../../../20261211-conformal-locality/choice/drift/normal/sign.md)且三点型非零的情形。
本组不要求内部图或排除奇点，给非线性退化处**每个**所述方向的约束。
若整张三点型为零，方向等式没有排除力。
这些论证尚未给实际模型的尺度律或 Comparator C。
