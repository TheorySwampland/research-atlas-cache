# 任意固定幂的速度下限

[速度方向 (1)](direction.md)中的幂八来自所引割线稿的时间窗口。
它可作如下放宽。
固定任意整数 $N\ge8$，保持 $tr/(1+|\log r|)\to\infty$，只需
$$
                         r^N/H(t)\to0 .                             \tag{1}
$$
此时[方向稿 (2)](direction.md)两项零值都成立。
各常数允许依赖 $N$。
本页是原割线各参数的变更核对，不给 $N$ 随列增长的结论。

## 比较窗口

在[相邻原格 (1)](../../../20261211-conformal-locality/choice/drift/normal/window.md)将下限改为 $\epsilon\ge t^{-N}$，时间半宽取 $b\epsilon^{-1/(2N)}$。
割线范数底项记为 $h_0\ge t^{-N}$，比较半宽 $T=h_0^{-1/(2N)}\le\sqrt t$。
仍可将底项乘固定常数以适应窗口的前因子。
对[局部范数 (1)](../../../20261211-conformal-locality/choice/drift/secant/norm.md)与[加强定义](../../../20261211-conformal-locality/choice/drift/secant/extension.md)同时作替换
$$
          m=8N,\qquad P=1000(m+1),
          \qquad W(z)=(1+|\log\ell(z)|)^m .
$$
$m$ 是对数权幂，与球面重数无关，$P$ 替代 $500$。
底项 $h_0$ 与观测长度仍是不同参数。
写 $d$ 为改过的范数。

下列比较均同原稿先固定 $N$。
新范数仍趋零，因为绝对屏蔽尾部可取任意固定幂。
对近极大中心有 $|w|=|\log\ell(z)|\le C d^{-1/m}$，可放宽到 $d^{-2/m}$，而 $T\ge d^{-4/m}$。
截去更远的高低观测范围仍有余量。
记 $\delta=d(1+|w|)^m$，活跃中心仍有 $\delta\to0$。

## 局部及全域估计中的幂次

* [降精度 (1)–(4)](../../../20261211-conformal-locality/choice/drift/secant/transfer.md)取 $M=\delta^{-1/(1000(m+1))}$，仍用 $B\le M$、$L\le M^{1/(4P)}$。
    条件对称化余项的 $\delta^2 M^{4m+12}$ 为 $O(\delta^{3/2})$。
    在 $B=B_0 L$ 处，近格尾部乘格数与权后至多 $C\delta (BL)^3(1+\log B)^m(1+L)^m(c BL)^{-P}$，乘 $L^P$ 后是 $O(\delta/L)$。
    $L^P\delta^{3/2}\le M^{1/4}\delta^{3/2}=o(\delta)$。
    超过该范围用绝对尾部，幂先按 $N$ 取得足够大。
    条件提升的输入类和几何完全不变，先送 $d\to0$ 的任意高次相对尾部仍按加强稿末段选固定 $B=B_0 L^a$。
* [整盒观测 (1)–(4)](../../../20261211-conformal-locality/choice/drift/secant/observe.md)中对数幂 $32,33,66$ 分别换成 $m,m+1,2(m+1)$。
    固定 $a<1/3$ 时，$d^{1-3a}$ 支付任意上述对数。
    无条件一阶式的外域对数半径取 $S=d^{-1/(16(m+1))}$，在变动中心处相应取 $\delta$ 代 $d$。
    二次余项的 $d^2 S^{2(m+1)}=d^{15/8}$，截断尾部的 $d S^{m+1-P}=O(d^2)$。
    因此保留该稿 (4) 的 $d^{5/4}$ 上盖即可。
    各远二幂层用 $(1+l)^m(2^{-\alpha l}+(1+l)^{-P})$ 仍可和。
* [局部检出 (2)](../../../20261211-conformal-locality/choice/drift/secant/detect.md)中的非平凡范围 $k\le C\delta^{-1/(m+1)}$ 仍在窗口余量内。
    [固定域强预紧](../../../20261211-conformal-locality/choice/drift/secant/compact.md)中正幂 $3/2-2\gamma$ 支付新的对数幂 $m$。
    格相位误差段将原来的 $t^{-4}$ 改取 $t^{-N-1}$，截断到 $(\log s)^a$ 单位、$a>0$ 足够小固定，由绝对屏蔽支付。
    其余 $s^{-c}\exp(C(\log s)^{C a})$ 除 $\delta\ge t^{-N}$ 仍趋零，因 $\log s\asymp t$。
* [局部单元](../../../20261211-conformal-locality/choice/drift/secant/action.md)、[远端积分](../../../20261211-conformal-locality/choice/drift/secant/outer.md)及[磁矩割线](../../../20261211-conformal-locality/choice/drift/secant/tangent.md)只在严格正的尺度幂或任意高次的截断幂旁增加固定对数幂。
    在双向谱处，$r^{-3}(1+|\log r|)^m$ 仍只留下能量三。
    [无穷远投影](../../../20261211-conformal-locality/choice/beta/projection.md)和[混合二次式](../../../20261211-conformal-locality/choice/drift/normal/mixed.md)所用固定精度的尾幂可仍取原来所需的 $100$，变化精度的权在两对模型中同时替换。
    固定格相位导致的格宽正幂误差可除任意固定次的 $t^{-N}$。

## 回到速度

在修改后的相邻原格稿中，窗口外速度上盖仍为 $O(e^{-c\epsilon^{-1/(2N)}}/\epsilon)$，趋于零。
其 (3) 的幅比误差仍是 $C\epsilon(1+|w|)^2$，在窗口内一致趋零。
(4) 的近极大中心由 $m>2$ 继续给出矛盾。
因此[相邻速度 (1)–(2)](acceleration.md)可在新短窗与新下限下使用，所读 $W_Z$ 未变，始终是同一精度一的线性坐标。
不需修改[圆锥结论](cone.md)。

由 (1) 及 $tr\to\infty$，有 $t^{-N}=o(H(t))$ 且 $H(t)^{-1/(2N)}=o(1/r)$。
在[相邻速度的扩窗论证](acceleration.md)中把 $1/8$ 改为 $1/(2N)$，最大值增倍区间的总长仍是 $o(1/r)$。
该处用于上盖的 $H=O(r^2)$ 仍由原来的 $t^{-3}$ 底误差就能得到，因为 $tr\to\infty$。
于是同样有该页 (5)。
最后[速度方向](direction.md)中的增长时间把初值 $H(t)\gg r^8$ 换为 (1)，取更大的固定 $A$ 即可。
该放宽仍未包括速度小于偏差的每个固定正幂的情形。
