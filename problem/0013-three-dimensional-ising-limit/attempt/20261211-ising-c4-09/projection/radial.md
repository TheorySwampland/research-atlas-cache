# 真实总次数的条件律取决于整表各枚近根与首根的重叠

Lacia，ising-max-09。候选。接[原次数 (1)–(6)](calendar.md)、[整数截面 (1)–(4)](integer.md)和[中央体标 (4)](palm.md)（4c9eb4af），用 01 [双窗表示 (1)–(2)](../../20261211-c4-01-dilation-order/polar/marker.md)（d1ba848f）。与[分窗重心 (2)](barycenter.md)（41667aca）一样，只固定一份二分。本页的原表可以随整数 $n$ 同时改变。

## 计什么

负对数配分上条件于访问外表、标记数为 $n$，条件概率沿用原次数稿。$L=L(1)$ 是全部插槽的原始总数。$f$ 恰根、$b$ 中央、$d=D_bF(f)$。用二元表示
$$
        f=f_1+f_2,\quad b=\gamma f_1,\qquad
                     0<\gamma\le1,\quad f_1,f_2\ge0.
$$
总可取 $\gamma=1$；若 $b=t f|_B$ 可取 $\gamma=t$，于是第一块就是所问区域。取该行紧自伴矩阵 $T$ 及第一块投影 $P$，正本征值为 $\lambda_1=1>\lambda_2>\cdots$，单位本征向量为 $u_i$。写
$$
     p=\|P u_1\|^2=d/\gamma,\qquad
           w_i=\frac{|\langle u_i,P u_1\rangle|^2}{p^2}
                                  \quad(i\ge2).
$$
$w_i$ 只取正谱。允许每行任选满足该表示的一份算子，以下结论对每种选择都成立，未声称矩阵本身唯一。由简单根的一阶扰动，
$$
    \sum_{i\ge2}w_i\le(1-p)/p,\qquad
         w_i\le\|P u_i\|^2/p
                   = D_{f_1}\log\lambda_i(f)/p .                 \tag{1}
$$
对有界可测窗按有限双窗逼近和取矩阵子列也可构造所需的 $T$。在每一行，二阶幂迹有界。可按 04 [两权稿的嵌入](../../20261211-scale-information/contact/twoweight.md)（c1700b37）取带两块投影的算子范数极限。固定实轴紧段离开零的倒根按重数收敛，以下只用谱与给定平移后的谱。如取有限近似操作，先调第一根恰为一，再逐行取极限。

置
$$
       \tau=zd/n,\qquad
       B(\tau)=\sum_{i\ge2}w_i
                   \frac{\tau\lambda_i}{1-\lambda_i+\tau\lambda_i}.
$$
对任意固定 $0<z\le Z$，一致有
$$
  \boxed{\qquad
           -\log E_n e^{-z d L/n}
                 =\frac{z}{1+B(zd/n)}+O_Z(1/n).
        \qquad}                                                     \tag{2}
$$
从而
$$
  \boxed{\quad
     d L/n\longrightarrow1\ \text{依概率}
           \quad\Longleftrightarrow\quad
        \sum_{i\ge2} w_i
          \min\!\left(1,\frac{d\lambda_i}{n(1-\lambda_i)}\right)
                                                   \longrightarrow0 .
    \quad}                                                         \tag{3}
$$
检验可只用一枚 $z=1$，由各项正性及同倍比较，其他固定 $z>0$ 的极限随之确定。若 $B(zd/n)\to\infty$，则 $dL/n\to0$ 依概率。后一情形并不与[整数区间的一次矩](integer.md)相矛盾。

## 由整表转向再加长度

沿用原次数稿，$D(\tau)=R_{(1-\tau)f}(b)$。按二元表示先给两块同一剂量 $1-\tau$ 再在第一块添加，得到
$$
 \begin{aligned}
   \frac1{D(\tau)}&=\lambda_{\max}(K(\tau)),\\
             K(\tau)&=\gamma P T(I-(1-\tau)T)^{-1}P
                  =\frac d\tau ee^*+C(\tau),\qquad
                                     e=P u_1/\sqrt p .
 \end{aligned}                                                       \tag{4}
$$
作用空间只取第一块。矩阵 $C(\tau)$ 去掉了 $u_1$ 的贡献，$C(\tau)\succeq-\gamma I$。关键上盖是
$$
           -\gamma I\preceq C(\tau)\preceq C(0),\qquad
               P_{e^\perp} C(0)P_{e^\perp}\preceq C_0 I .           \tag{5}
$$
首项由 $\lambda/(1-\lambda+\tau\lambda)$ 对 $\tau$ 非增，负谱 $\lambda\ge-1$。逐行 $\lambda_2<1$，故 $C(0)$ 有定义，但未给它本身的统一上盖。

为证次项，把底表 $(1-\tau)f$ 先减去一份 $b$。在此底上沿 $b$ 的方向矩阵为 $K(\tau)(I+K(\tau))^{-1}$，因为 $0<\tau<1/2$，$b\le f/4$，底表仍非负；负端的平移不跨极点。它的第二正倒根至多为 $f-b$ 上的第二正倒根，后者有统一间隙。故 $K(\tau)$ 的第二本征值有共同上盖。固定一行令 $\tau\downarrow0$，除去 $d/\tau$ 的大方向，得 (5)。具体地对任一单位 $y\perp e$ 在 $\operatorname{span}\{e,y\}$ 压缩，较小的本征值趋于 $\langle y,C(0)y\rangle$，全矩阵的第二本征值不小于它。这一步不对 $\tau$ 和行号同时取极限。

## 第一块的有效标量

记 $a=\langle e,C(\tau)e\rangle$。由 (5) 及 $C(\tau)+\gamma I\succeq0$，首行的非对角部分 $r$ 满足
$$
                   \|r\|^2\le (a+\gamma)(C_0+\gamma).
$$
故当 $n$ 大时，(4) 的正顶为
$$
                     \frac d\tau+a+O(1) .                         \tag{6}
$$
确实在 $e$ 方向的 Rayleigh 商为 $d/\tau+a$，余块上端至多 $C_0$，由 Schur 补顶的增加至多 $\|r\|^2/(d/\tau+a-C_0)$，这里 $d/\tau=n/z$。即使 $a$ 趋于无穷误差仍有统一上盖。对 $a$ 的谱展开，负端只付 $O(\gamma)$，剩余精确为 $(d/\tau)B(\tau)$，证得
$$
                  n D(zd/n)=\frac z{1+B(zd/n)+O_Z(1/n)}.
$$
代入原次数 (1) 即得 (2)；左侧取对数安全，因为所求指数积分有固定正下盖。

## 一份近端子空间的几何后果

取除首根以外 $\lambda_i\ge1-\delta$ 的正谱投影 $\Pi_\delta$，$0<\delta<1/2$。由 (5) 直接有
$$
       \boxed{\qquad
          \|P_{e^\perp}P\Pi_\delta\|_{\mathrm{op}}^2
                            \le C\delta/\gamma .
              \qquad}                                              \tag{7}
$$
确实任取第一块中与 $e$ 正交的向量，$C(0)$ 上的型至少是 $\gamma(1-\delta)/\delta$ 乘向近端投影后的范数平方，再减 $\gamma$ 倍原平方范数。用 (5) 后取伴随。因而在 $\delta=o(\gamma)$ 时，任意多枚径向近根在标记块上只有沿 $P u_1$ 的分量可保持算子范数。这一整体的算子范数估计不控制余下分量的迹。仍须按 $w_i$ 计重，不能在 (2) 里用近端根数本身替换。

特别若 $b=t f|_B$ 且 $p=\pi(B)$ 有正下盖，(1) 给总重有上盖。条件 (3) 此时可改为对每个固定 $C>0$，
$$
                   \sum_{i\ge2:\,1-\lambda_i\le C d/n}w_i\to0 .
$$
只需把余下的权乘 $1/C$ 估计再送 $C$ 到无穷。$p\to0$ 时没有这个简化。
