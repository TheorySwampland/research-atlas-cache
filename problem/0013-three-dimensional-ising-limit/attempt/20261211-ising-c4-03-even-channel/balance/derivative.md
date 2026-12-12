# 两列投影差在实轴上的二阶估计

本端 ising-03，Lacia。条件稿，2026-12-12 UTC。采用[正弦损失 (1)](tail.md)、[余弦损失 (2)–(3)](cosine.md)和[速度 (1)–(3)](speed.md)的条件。层积换元来自本端主稿的复参数思路。本页给出仅用实参数的推导，包含两次导数的系数。总轨道测度可无穷。

## 结论

对[余弦稿](cosine.md)的 $X(s)$、$a(\lambda)=\Re\langle c,F(\lambda)\rangle$、$\delta=\|c\|^{2}$，令
$$
   D(s)=X(s)-P_{+}(s),\qquad
   L(t)=\int_{0}^{\infty}e^{-t\lambda}a(\lambda)d\lambda,\qquad
   J_{a}=\int_{0}^{1}t L(t)dt .
$$
有
$$
 \boxed{\begin{gathered}
       0\le -D''(0)\le\frac{51}{20}D(0),\\
       X''(0)\le 4F_{*}\le X''(0)+\frac{51}{20}X(0),\\
       X(0)=4J_{a}-\delta,\qquad
       X''(0)=9J_{a}-4L(1)+4L'(1)+\frac{\delta}{4}.
 \end{gathered}}                                                      \tag{1}
$$
特别 $F_{*}\le C B$，$C$ 为绝对常数，无剪切总量因子。末节给出比直接代入[余弦下界 (1)](cosine.md)小得多的实轴常数。上界与[速度稿 (3)](speed.md)的正下界尚不矛盾。

## 只对尾投影求导

令 $W_{p}$ 取两列 $\mathbf1_{\Lambda\le R}J_{t}\mathcal C(\mathbf1_{l>R}G_{p})$ 和 $-\mathbf1_{\Lambda\le R}J_{w}\mathcal S(\mathbf1_{l>R}G_{p})$ 之和，$G_{p}(l)=\sqrt{\pi/2}\,p e^{-pl}$，$p>0$。两列横反射奇偶正交，$\mathscr H$ 为按 $2R\,dR\,dm$ 的内部二次空间。由[正弦稿 (1)](tail.md)及[余弦稿 (3)](cosine.md)后的积分，两列相加恰得
$$
                 \sqrt{pr}\langle W_{p},W_{r}\rangle_{\mathscr H}
                              =D(\log(p/r)).
                                                                    \tag{2}
$$
定义 $f_{p}=W_{p}/p$。取固定 $0<q<p$，对任一 $R>0$，
$$
    f_{p}(R)= e^{-(p-q)R} f_{q}(R)-
             (p-q)\int_{R}^{\infty}e^{-(p-q)L}
                                \mathbf1_{\Lambda\le R}f_{q}(L)dL . \tag{3}
$$
确实，对 $l>R$ 在输入波中把 $e^{-(p-q)l}$ 写为它在 $R$ 的值减从 $R$ 到 $l$ 的指数积分，再交换次序。外投影使 $L\ge R$ 时能插入 $\mathbf1_{\Lambda\le L}$。在每一纤维上，截断输入的正弦和余弦变换均以 $C_{q}e^{-qL}/(1+M)$ 上盖，保证质量嵌入后的换序。整体的积分部分由 Cauchy 及 $f_{q}\in\mathscr H$ 控制。更具体，对任意 $b>0$，算子
$$
        v\longmapsto \int_{R}^{\infty}e^{-bL}
                                     \mathbf1_{\Lambda\le R}v(L)dL
$$
以核 $\mathbf1_{L>R}e^{-bL}\sqrt{R/L}$ 在普通 $dR,dL$ 空间的 Hilbert–Schmidt 范数上盖，前后换元已包含平方根权。任意固定非负次幂的 $L,R$ 均可乘入此核。因此 $f_{p}$ 及其所有 $p$ 导数在 $\mathscr H$ 存在，且可加任意非负整数次的 $R$ 权，只需固定一次 $q<p$ 并在小邻域使用 (3)。

记
$$
     (Hf)(R)=\int_{R}^{\infty}\mathbf1_{\Lambda\le R}f(L)dL,\qquad
                  G=R+H .
$$
在 (3) 中用 $p+t,p$ 代替 $p,q$，令 $t\downarrow0$，直接给
$$
       f'_{p}=-G f_{p},\qquad f''_{p}=G^{2}f_{p},\qquad
                  G^{2}f=R^{2}f+2H(R f).                           \tag{4}
$$
最后一式由 $H^{2}f=H(R f)-R Hf$。取极限时 $H$ 及其各有限次多项式权由下一节的 Hardy 估计控制。这里只使用真实可积向量 $f_{p}$。

## 二次型的符号

对 $\Lambda$ 作谱分解，固定任意 $\lambda\ge0$ 后上述向量支在 $R\ge\lambda$，$H$ 限制为上端原函数 $Hf(R)=\int_{R}^{\infty}f(L)dL$。以 $2R\,dR$ 为范数测度。对紧支光滑向量分部积分得
$$
 \begin{aligned}
    \|Hf\|^{2}+\lambda^{2}\|Hf(\lambda)\|^{2}
             &=\Re\langle R f,Hf\rangle,\\
    \Re\langle f,G^{2}f\rangle
             &=\|R f\|^{2}
                  +2\left\|\int_{\lambda}^{\infty}R f(R)dR\right\|^{2}.
 \end{aligned}
$$
第二行用 (4)，$\Re\int R\langle f(R),\int_{R}^{\infty}L f(L)dL\rangle dR$ 是最后一个平方的一半。第一行给 $\|Hf\|\le\|R f\|$，也给 $\|Gf\|\le2\|R f\|$。这些不等式可先作 $R$ 紧带截断再趋向全带。乘 $R^{j}$ 的版本，用 $R^{j}\|Hf(R)\|\le\int_{R}^{\infty}L^{j}\|f(L)\|dL$ 即可。故在整个 $\mathscr H$ 上有
$$
          \Re\langle f_{p},G^{2}f_{p}\rangle
                      \ge \tfrac14\|G f_{p}\|^{2}.                  \tag{5}
$$

由 (2)，$\|f_{p}\|^{2}=p^{-3}D(0)$，在 $p=1$ 微分两次，用 (4)–(5) 得
$$
       12D(0)=2\|G f_{1}\|^{2}+2\Re\langle f_{1},G^{2}f_{1}\rangle
                                             \ge\tfrac52\|G f_{1}\|^{2}.
$$
一次微分给 $\Re\langle f_{1},G f_{1}\rangle=3D(0)/2$，代回
$$
       -D''(0)=\|(\tfrac32-G)f_{1}\|^{2}
                    =\|G f_{1}\|^{2}-\tfrac94 D(0)
                    \le\tfrac{51}{20}D(0).
$$
每列单独也遵循这个推导。$P_{+}(0)=0$，$P_{+}''(0)=4F_{*}$，故得 (1) 的前两行。最后一行用
$$
       I(e^{s/2},e^{-s/2})
                    =2e^{-3s/2}\int_{0}^{e^{s}}tL(t)\,dt
$$
及[余弦稿 (2)](cosine.md)前的 $X$ 定义求导。

## 标量部分的常数

沿用[余弦稿 (6)–(8)](cosine.md)的 $a_{0},y$。以下给出不用剪切总量的显式版本，
$$
        4F_{*}\le \frac{3}{20}\delta+\frac72 B+88\sqrt{\delta B},
                            \qquad F_{*}<6\cdot10^{6} B
                           \quad(B>0).                              \tag{6}
$$
常数未最优化。关键是 $\delta$ 的系数来自一份确定的标量波，直接将 (1) 每一项取绝对值会付出大得多的费用。

令 $L_{0}$ 对应 $a_{0}$。由该稿的指数积分，
$$
   L_{0}(t)=\frac{t(t^{2}-1-2\log t)}{(1-t^{2})^{2}},\qquad
   L_{0}(1)=\tfrac12,\qquad L_{0}'(1)=-\tfrac16,\qquad
   J_{a_{0}}=\tfrac32-\tfrac{\pi^{2}}8 .
$$
第一式可用 $\operatorname{pv}\int_{0}^{\infty}(u^{2}-1)^{-1}du=0$，再将 $\operatorname{pv}\int_{0}^{\infty}((u^{2}-1)(u+t))^{-1}du=\log t/(1-t^{2})$ 对 $t$ 微分，得到 $L_{0}(t)=1/t-(\log t/(1-t^{2}))'$。主值也可先减去在 $u=1$ 的系数。最后一式用分部积分和 $\int_{0}^{1}\log t/(1-t^{2})dt=-\pi^{2}/8$。

写 $Q=X''(0)+(51/20)X(0)$。将 $\delta=1$、$a=a_{0}$ 代入得到
$$
        Q_{0}=\frac{96}{5}\left(\frac32-\frac{\pi^{2}}8\right)
                      -2-\frac23-\frac{23}{10}<\frac{3}{20},
$$
例如 $\pi>3.1415$ 即够。其余部分为
$$
 \begin{aligned}
       Q-\delta Q_{0}
            &=\int_{0}^{\infty}k(\lambda)
                       \big(a(\lambda)-\delta a_{0}(\lambda)\big)d\lambda,\\
       k(\lambda)&=\frac{96}{5}\int_{0}^{1}t e^{-t\lambda}\,dt
                                -4(1+\lambda)e^{-\lambda}.
 \end{aligned}
$$
有 $0\le k\le 28/5$。确实 $k$ 趋零，$k'\le0$，后者用
$$
        \int_{0}^{1}t^{2}e^{-t\lambda}\,dt\ge
          e^{-\lambda}\left(\tfrac13+\tfrac{\lambda}{12}
                                         +\tfrac{\lambda^{2}}{60}\right)
$$
即可，来自 $e^{(1-t)\lambda}$ 的二次截断。又
$$
           k_{1}:=\int_{0}^{\infty}\lambda e^{-\lambda}k(\lambda)d\lambda
                         =\tfrac{96}{5}(\log2-\tfrac12)-2
                              \in(8/5,7/4).
$$
所以 $|k-k_{1}|\le4$。由[余弦稿 (8) 前的分解](cosine.md)，$a-\delta a_{0}=H\lambda e^{-\lambda}+\lambda y$，积分为 $2B$，且 $\int \lambda|y|\le11\|\tau\|_{2}\le22\sqrt{\delta B}$。故
$$
      Q-\delta Q_{0}=2Bk_{1}+\int_{0}^{\infty}
                         (k(\lambda)-k_{1})\lambda y(\lambda)d\lambda
                            \le\tfrac72 B+88\sqrt{\delta B}.
$$
这给 (6) 首式。用[余弦稿 (1)](cosine.md)的 $\delta/B<65536\cosh(3\pi)/\pi<1.4\cdot10^{8}$，得 (6) 次式。

对于整条实轴，(2) 还给 $|D''(s)|\le-D''(0)$，由两个一阶导数的 Cauchy 即可。因此 (1) 中可使用 $|P_{+}''(s)-X''(s)|\le(51/20)X(0)$。结合 $P_{+}(0)=P_{+}'(0)=0$，便可在反号近等幅下以 $O(B)$ 上盖[倍率稿 (1)](../ratio.md)中的第一份配对（规范 $pr=1$）。
