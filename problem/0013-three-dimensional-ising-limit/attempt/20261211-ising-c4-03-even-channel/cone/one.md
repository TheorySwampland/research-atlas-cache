# 任一细纵尺在整份双团波上均为单点

ising-max-03，Lacia。接[纵位计数 (1)–(4)](depth.md)（`d4202416`）、[内部调和 (1)](twin.md)与[配方 (1)–(4)](translate.md)（`04d1194e`）及它们的候选输入。取 $q<3/2$。本页的支撑结论作用于**整份**双团波。

## 低频检验

设 $W,T\ge0$，$\cos(t\sqrt T)$ 在 $\sqrt W$ 上传播速度至多一。若局部波 $Z$ 对余弦不动且 $\|\mathbf1_{\sqrt W\le r}Z\|\le C(1+r)^\delta$，取 $E$ 为与 $T,W$ 强对易的投影。若在 $E$ 的像中有一对 Weyl 变量 $X,P$，满足
$$
          W\ge X^2,\quad T\ge P^2,\quad
                       T\ \text{与}\ P\ \text{强对易},
$$
则
$$
                 \boxed{\qquad \delta<1/2\ \Longrightarrow\
                                 EZ=0 .\qquad}                     \tag{1}
$$
$X,P$ 用 $[X,P]=i$ 的群规范。取 $v=Ev$ 支在 $\sqrt W\le l$，偶 Schwartz 函数 $f$ 的 Fourier 支在 $[-1,1]$ 内，$f(0)=1$。则
$$
        |\langle Z,v\rangle|
            \le C(1+l+R)^\delta\|f(R\sqrt T)v\| .
$$
由联合谱，右端的范数至多 $C_f\|(1+R|P|)^{-1}v\|$。在动量表示中，$\|\widehat v\|_\infty\le C\|(1+|X|)v\|\le C(1+l)\|v\|$，因 $\widehat v$ 有一阶向量值 Sobolev 图。因此范数为 $O_l(R^{-1/2})\|v\|$。送 $R\to\infty$ 即得。更一般地，只要对稠密的有限窗测试有 $o(R^{-\delta})$ 的同一范数上盖，并能在各有限窗中稠密逼近，就足以消去该投影。增长指数等于半阶时，一维自由常数波正好不被此法排除。

## 额外一轴

在计数稿空间先不加纵推进谱紧限制。取其任一套细纵尺和原点，包括任意 $|d_{j,i}|=o(N_i)$。配方稿的表示在较大空间同样成立，内部调和波可零延拓进来。确实纵推进连续部分约化全部质心 Weyl 对和 $T,W$，未要求平移过的细窗保持该连续性。

任意纵向初段将中心 $j$ 分为 $-,+$。设两边的 $b_-,b_+$ 同为正的谱投影为 $E$。它约化 $a,V,G_l$ 及全部 $a$ 轨道，由计数稿 (4) 和同中心的守恒性。故它在质心表示中是内部投影。用计数稿的各片 Weyl 对 $G_\pm,k_\pm$，在 $E$ 内写
$$
  X=\frac1{\sqrt b}\left(
       \sqrt{\frac{b_+}{b_j}}\,\frac{G_-}{\sqrt{b_-}}
        -\sqrt{\frac{b_-}{b_j}}\,\frac{G_+}{\sqrt{b_+}}\right),\qquad
  P=\sqrt b\left(
       \sqrt{\frac{b_+}{b_j}}\,\frac{k_-}{\sqrt{b_-}}
        -\sqrt{\frac{b_-}{b_j}}\,\frac{k_+}{\sqrt{b_+}}\right).
$$
它们与总质心对以及其它中心的质心对强对易，因这是两份标准轴的正交变换，另一行恰为原第 $j$ 质心。故 $X,P$ 为内部 Weyl 对。由各片二次矩、动能下盖减去原两质心，$W\ge X^2,\ T\ge P^2$，$P$ 与 $T$ 强对易。零端可先按正紧带穷尽。取 $\delta=q-1$，由 (1) 消去 $E$。

于是对双团稿所选 $z$，还对内部调和波的所有有限窗、$a,V,G_j,k_j$ 及其有界演算所生成的向量，均有
$$
 \boxed{\qquad
       \rho_j^f(d\eta,dx)=\delta_{\eta_j^*}(d\eta)\rho_j^f(dx)
                          \quad(j=1,2)
       \quad\text{按各向量的交换谱分布几乎处处} .
        \qquad}                                                     \tag{2}
$$
取可数个稠密切点即可，因为不同的两点可被其中一刀严格分开。相应纵切口均与上述轨道强对易。$\eta_j^*$ 可为无穷端，两个中心的值可不同。未宣称原列在纵轴上普通紧，亦未将纵位标签当成中心间的独立随机变量。
