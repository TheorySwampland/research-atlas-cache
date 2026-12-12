# 每个空间自旋和两种反演号中的初级态计数

采用[实际磁场径向特征标 (1)](character.md)、[角峰分离 (2)](mirror.md)及全部前提，特别是额外 E。$N_{j,\chi,\varepsilon}(E)$ 计 $D\le E$ 的非真空初级**多重态数**，$j$ 是整数自旋，$\chi$ 是空间中心反演号，$\varepsilon$ 是磁翻号。取 $f_X>0$ 为该实际切线的[原格薄膜常数 (3)](oblique.md)。则对每个固定 $C<\infty$，在 $0\le j\le C E^{1/3}$ 和全部四种符号组合上一致有
$$
    \boxed{\qquad
          \log N_{j,\chi,\varepsilon}(E)=
                    3(\pi f_X)^{1/3} E^{2/3}+o(E^{2/3}).
                       \qquad}
 \tag{1}
$$
相同主项也适用于该扇区全部径向多重态、乘回 $2j+1$ 的态数、或不分区的全部态数。$E$ 是球面能量上限，E 前提仅在文字中使用。所给为对数首项，未给固定宽的单能级窗口或态数本身的乘法渐近。

热迹中的比较更精确。令 $H_{j,\chi,\varepsilon}(t)$ 计该扇区全部多重态的 $\sum e^{-t\Delta}$，$H^{\rm pr}$ 只计非真空初级。$H_0(t)$ 为全部自旋零态的迹，含所有符号。则在 $j\le C/t$ 上一致，
$$
  \boxed{\qquad
       H_{j,\chi,\varepsilon}(t)\sim\frac{2j+1}{4}H_0(t),\qquad
       H^{\rm pr}_{j,\chi,\varepsilon}(t)
                            \sim t^3\,\frac{2j+1}{4}H_0(t).
                      \qquad}
 \tag{2}
$$
自旋在本页是三维旋转群表示标号，与单站取值 $\pm1$ 的 Ising 自旋分开。关于三维 Ising 初级态计数的物理预测及资料可比较 [Fitzpatrick 与 Ring](https://arxiv.org/abs/2611.35090)。一般热有效理论的细分能量及自旋预测可见[高能 CFT 数据](https://arxiv.org/abs/2306.08031)。下文只取上述实际磁场链的结果。

## 自旋零的正积分

记 $A=4\pi f_X$，$Z(t)=Z_+(t,0)$。由[普通峰 (2)](rotation.md)有 $\log Z(t)\sim A/t^2$。用归一 Haar 测度，
$$
                 H_0(t)=\int_{SO(3)} Z_+(t,g)\,dg .
$$
被积函数在所有真转动上都正。由[有限能量分解](character.md)的 $j\le\Delta$ 对初级和各级后裔均成立，故
$$
       |Z_+(t,\theta)-Z(t)|
                \le |\theta|\,\operatorname{Tr}(D e^{-tD})
                \le C|\theta|\,t^{-3} Z(t).
$$
最后一步对凸函数 $\log Z$ 取 $t/2$ 与 $t$ 的割线。于是
$$
                        c t^9 Z(t)\le H_0(t)\le Z(t).
 \tag{3}
$$
下界只需积分 $\theta\le c' t^3$，旋转群该邻域的体积至少 $c'' t^9$。由[统一分离 (2)](mirror.md)，对任意固定 $\delta>0$，$\theta\ge\delta t$ 的积分相对 $H_0(t)$ 指数小于一，即至多 $e^{-c_\delta/t^2}$。含空间反向或磁翻号的整个积分亦然。该步骤用的是正的实转角积分，没有将其当作实角势的正配分来解析延拓。

## 角投影及后裔扣除

用特征标投影，取 $SO(3)$ 上自旋 $j$ 的 $\chi_j$，再以恒等或中心反演、恒等或磁翻号各两项作符号平均，得到 $H_{j,\chi,\varepsilon}$，四项前各有系数 $1/4$ 和对应的号。$|\chi_j|\le2j+1$。在 $\theta\le\delta t,\ j\le C/t$，由
$$
                   \chi_j(\theta)=\sum_{m=-j}^j e^{im\theta}
$$
有 $\chi_j/(2j+1)=1+O(C^2\delta^2)$。故 (3) 后的集中性给 (2) 第一式，先送 $t$ 再令 $\delta\downarrow0$。

以相同方法投影 $B(e^{-t},g)Z_\eta(t,g)$。$B$ 在正交群上有共同上盖，在真转动小角区有
$$
        B(e^{-t},g)
               =(1-e^{-t})\big((1-e^{-t})^2+
                                      2e^{-t}(1-\cos\theta)\big)
                  = t^3(1+O(t+\delta^2)).
$$
由[特征标 (1)](character.md)，所得是初级和加上真空多项式与消去一级关系的改正。真空多项式贡献有界。若自旋 $j$ 有一级改正，其来源只可能是自旋 $j+1$、能量 $j+2$ 的真实初级，重数由[能级上盖 (1)](count.md)至多 $\exp(C'(1+j)^{2/3})$。在所用范围这两项相对 $t^3 H_0(t)$ 都可忽略。其余尾同样指数小，得 (2) 第二式。此处允许指定的 $j$ 随 $t$ 变化。

## 不需额外谱密度的对数 Tauber 论证

全部相关正迹 $H$ 满足 $\log H(t)=A/t^2+o(t^{-2})$，一致于 $j\le C/t$。对 $N(E)$ 先用 $N(E)\le e^{tE} H(t)$，取 $t=(2A/E)^{1/3}$ 得所需上盖。反向对任意固定 $0<\delta<1/3$，以 $H(t)$ 归一权 $e^{-t\Delta}$，则
$$
         \Pr\left(\left|\frac{\Delta}{2A/t^3}-1\right|>\delta\right)
                                     \le 2e^{-c_\delta/t^2}
$$
在充分小 $t$ 时成立。上尾用 $H((1-h)t)/H(t)$ 及指数 Markov，指数的 $t^{-2}$ 系数为
$A((1-h)^{-2}-1-2h(1+\delta))<0$
在固定小 $h>0$ 成立。下尾用 $1+h$ 和 $1-\delta$。这些迹用同一 $j$，只需最初的 $C$ 放大一个固定倍。令 $t=(2A(1+\delta)/E)^{1/3}$，保留该集中段，在计数时每份还原至少 $e^{2A(1-\delta)/t^2}$，得
$$
               \log N(E)\ge
                       (A+2A(1-\delta)+o(1))t^{-2}.
$$
送 $\delta\downarrow0$ 得 $3(A/4)^{1/3}$，即 (1)。去掉分区时上盖用 $Z$、下盖取任一固定分区即可。
