# 每个角阶的非线性磁调和矩都有严格增益

ising-max-10，Lacia。接[单阶选向 (1)–(8)](focus.md)（31d386cc）、[相切小片 (1)–(7)](cap.md)（3f8fd452）、[短弧 (1)–(3)](arc.md)（d4e80b3c）、t13y [单环 (1)–(7)][annulus]、[线性磁窗 (1) 及共形标定 (2)][harmonic]（research-task Git blob 0d5cfc64503ff22b3c4150132f24fc903d714035、c0c0df8db83304b97b707fee4ec794a749195bcd）及其候选前提。全篇取题定最近邻三维临界无限自由态的任意实际磁切线，$K_X(1)=1$。没有预设 E。

## 全阶

按上述球面面积规范，写 $n=1+j,\ h_X(u)^2=K_X(1/u)/u$。有
$$
  \boxed{\quad
       c\,\frac{\sqrt n}{h_X(n^{7/8})}\le c_j(X)\le C\sqrt n,\qquad
       \frac{c_j(X)}{c_j^{\rm lin}(X)}\ge c n^{(\alpha-1/2)/8}.
     \quad}                                                         \tag{1}
$$
任意 $\theta\in((1+\delta_+)/(5/2+\kappa),1)$ 也可将 $7/8$ 换为 $s=(3+\theta)/4$，将第二式中的 $1/8$ 换为 $1-s$。这里 $\delta_+=\beta-1/2$，$\kappa>0$ 为单环稿所用自由壁幂余量。$c_j^{\rm lin}$ 用实心单位球内全部线性磁窗的闭包。等价地，最优单位 Riesz 读数在此线性闭包中的投影平方至多 $C n^{-(\alpha-1/2)/4}$，在所有角频率上一致。对一般 $s$ 为 $C_s n^{-2(1-s)(\alpha-1/2)}$。可见严格幂增益也适用于增长极稀疏的任意阶列。尚未得到共形标定的 $s=1/2$。

## 两项误差一起压低

取大 $j=N^2$，单阶稿在局部单位 $U=X_{1/N}$ 中的 $r=N^{-\theta},\ d=\sqrt{r/N}$。t13y 单环稿 (3) 在 $L=1$，及该稿 (4)，分别给
$$
        \|\xi-F\|_2+\|\mathcal L\xi-\lambda_F\|_{\dot H^{-1/2}}
           \le \frac{C\sqrt{\log(2/r)}\,r^{5/4+\kappa/2}}
                          {\sqrt{h_U(1/r)}} .
$$
这里 $F$ 是已投到半边长一的真面方片读数，$\xi$ 为正反推进平均。用
$$
     \frac{h_U(1/d)}{\sqrt{h_U(1/r)}}
         \le C (r/d)^{\delta_+} r^{-\delta_+/2}
         = C N^{\delta_+/2}
$$
得单阶稿 (1) 所需的两项乘 $\sqrt N h_U(1/d)$ 后至多
$$
                 C\sqrt{\log(2N)}
                          N^{[1+\delta_+-(5/2+\kappa)\theta]/2}=o(1).
$$
因 $\delta_+<1/4$ 可取 $\theta=1/2$。用单阶稿 (3)–(6) 的同一方向选取，真面二维窄频卷积后的二次代价为 $C\sqrt{r/N}$，再绕所选轴取角投影得 $C\sqrt r/N$。该读数已在原单位球内，单阶稿 (7) 信号至少 $c\sqrt r/h_X(N/d)$。$N/d=j^{(3+\theta)/4}$，得第一式下盖。有限小阶按线性窗下盖补上。上盖为短弧稿。第二式由 t13y 的线性标定和 $h_X(n)/h_X(n^s)\gtrsim n^{(1-s)(\alpha-1/2)}$ 直接得出。

若只取[小片稿](cap.md)的分段倒数平方和，单环稿 (5)–(6) 给更小的 $s=31/40$，有幂小比例的例外阶。两种结论都只在球内非线性响应上给幂改进，尚未把每条实际切线识别为固定点。

[annulus]: https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/annulus.md
[harmonic]: https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/harmonic.md
