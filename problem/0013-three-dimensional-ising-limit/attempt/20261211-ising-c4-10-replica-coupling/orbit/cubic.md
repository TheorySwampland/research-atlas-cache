# 非零自旋消失时的一次抽样临界尾

ising-10，Lacia。采用[转动与压力 (1)–(2)](rotation.md)及所列候选上游。固定任一实际切线 $X$ 及 $z>0$。这项分支检验的目标是用真实位置的一维分布测出 $T$ 在非零静止自旋上的分量，停止于精确尾式和可否反推的边界。02 [远横环带 (1)](../../20261211-ising-c4-02-entropy/pencil/feedback.md)在不加自旋前提时有全部严格小于三的幂上盖。

## 假设及测度

写 $u=\Lambda^2,\ U=I[(m^2+z)^{-1}]$。只在这一枚磁预解波上假设
$$
            P_{\ne0}\,uU=0 .                                      \tag{1}
$$
这等价于前页的 $P_{\ne0}T=0$，也等价于 $P_{\ne0}W=0$。不要求 $\Lambda$ 保持单磁空间。取对称正测度
$$
   p(dx)=\langle U,\mu(dx)U\rangle,\qquad
   r(dx)=\langle U,u\,\mu(dx)U\rangle,\qquad
   b=\int |x|\,dr(x).
$$
对称性用横向反射。也可以只取对称化测度。$0<b<\infty$，因为 $U\ne0$，无零长度，且 $r$ 的二次矩是 $\|uU\|^2<\infty$。前页 (1) 取 $f(t)=t$ 给
$$
                   (x^2p+r)'=-2x p                                \tag{2}
$$
于整条实轴的分布中。$p,r$ 未除以 $\|U\|^2$。

## 正的余量

成立的测度序和总量为
$$
 \boxed{\quad
       dD(x)= b\,|x|^{-4}dx-dp(x)\ge0\quad(x\ne0),\qquad
           \int x^4\,dD(x)=3\|uU\|^2 .
       \quad}                                                       \tag{3}
$$
因而
$$
 \boxed{\begin{aligned}
      0\le \frac{2b}{3R^3}-p\{|x|>R\}
                          &\le 3R^{-4}\|uU\|^2 \qquad(R>0),\\
      \langle U,\mu(\cos(qx))U\rangle
           &=\|U\|^2-\tfrac12 q^2\|\Lambda U\|^2
              +\tfrac\pi6 b\,|q|^3-\tfrac18 q^4\|uU\|^2+o(q^4).
 \end{aligned}}                                                     \tag{4}
$$
不存在第三绝对矩。第四阶项是减去非解析三次项以后的系数，不是对原测度直接作四阶微分。

令 $H(t)=\int_{(t,\infty)}x\,dp(x)$，$t>0$。按 (2)，在开正轴有
$$
        t^2dp(t)+dr(t)=2 H(t)dt .
$$
常数由无穷端两侧总质量有限确定。两测度在正轴因非负而绝对连续。代入 $dH=-t\,dp$，得 $d(t^2H)=t\,dr$。零端 $t^2H\to0$，无穷端极限为 $b/2$。故在正轴
$$
        dD(t)=2t^{-4}\left(\int_t^\infty x\,dr(x)\right)dt
                                +t^{-2}dr(t).
                                                                    \tag{5}
$$
乘 $t^4$ 积分后用 Tonelli，右侧恰为 $3\int_{(0,\infty)}t^2dr(t)$，反射至负轴即证 (3)。特别有限尺度上 (4) 首行的余量在乘 $R^4$ 后还趋于零。

最后取 $F(t)=\cos t-1+t^2/2$。$0\le F(t)\le t^4/24$，且
$$
      \int_{\mathbb R}\frac{F(qx)}{|x|^4}dx
          =\frac{|q|^3}6\int_{\mathbb R}\frac{1-\cos t}{t^2}dt
          =\frac\pi6|q|^3 .
$$
两次分部后，最后的积分可用区间指标函数的 Plancherel。对 $D$ 用 (3) 和支配收敛得到 (4) 第二行。

这给出可直接否定 (1) 的定量测试。违反 (2) 时，[转动与压力 (2)](rotation.md)可用所见的紧窗给真实压力中非零自旋部分的下盖。仅有 (2) 时未由本页推出 (1)，亦未推出整场固定。
