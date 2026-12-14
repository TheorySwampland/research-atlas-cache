# 归一热核在球面所有非零角动量上严格为负

沿用[全空间补偿稿 (1)–(3)](gygap.md)的实际切线及候选输入。球面角度取概率面积 $d\omega$。在半径 $R$ 的球上放磁源，在球心只作一次热插入，考察核
$$
              L_0(Rn,Rm),\qquad n,m\in\mathbb S^2 .
$$
记它在 $\ell$ 次球谐上的本征值为 $b_\ell(R)$，重数 $2\ell+1$。则有纸面候选结论
$$
 \boxed{\quad
       b_0(R)\asymp p(R)^2 A(R),\qquad
       -b_\ell(R)\asymp \ell^{-2} p(R)^2 A(R/\ell)
                             \quad(\ell\ge1).
       \quad}                                                       \tag{1}
$$
常数对所有实际切线、半径和阶数一致，包括任意有限低阶。于是若先对球面磁表 $f$ 消去球平均，$\mathcal B=-L_0$ 在该表的二次型恰与
$$
                p(R)^2\sum_{\ell\ge1}
                     \ell^{-2}A(R/\ell)\|f_\ell\|_{L^2(d\omega)}^2
$$
可比，$f_\ell$ 为正交分量。这是**单个**热点对源方差的一阶影响。物理的球面积和磁场单位可在两边同时乘回。若在固定端 $G(r)\propto r^{-2d}$、$p(r)\propto r^{-h}$，除掉总量后所得即零均值表的 $H^{-1-(h-2d)/2}$ 范数平方。这里不预设幂律。

## 1　对角尖点与上盖

对 $\ell\ge1$，取任一实单位球谐 $Y_\ell$，用 $\mu_a$ 表半径 $a$ 上的 $Y_\ell(n)d\omega(n)$。这份磁表自动与球心磁腿正交。故 $\mathcal B$ 在所有 $\mu_a$ 的张成上半正定，由[矩阵场序 (8)](matrixghs.md)或有限点求积逼近。旋转不变和 Funk–Hecke 公式给
$$
  \mathcal B(\mu_a,\mu_b)
     =-\frac12\int_{-1}^1
             L_0(an,bm) P_\ell(z)\,dz,\qquad n\cdot m=z ,
$$
$P_\ell$ 取 $P_\ell(1)=1$。先看 $a=b=R$。零次上、下盖直接由[全空间补偿稿 (3)](gygap.md)积分。对非零阶，以弦长 $d$ 分成光滑二进环带。每带的贡献至多
$$
       C p(R)^2 A(d)(d/R)^2
              \min\big(1, (R/(\ell d))^4\big).
$$
一份界用 $|P_\ell|\le1$，另一份在角面分部积分两次球面 Laplace 算子，插入 $[\ell(\ell+1)]^{-2}$，核及截断的导数由所引 (3) 控制。最大一带可含对径处，用弦长平方作截断即可。按 $A$ 的滑动幂求和得 (1) 上盖。

## 2　跨球试探

下面要用比两面可比更精细的一次短弦。对 $a,b$ 在 $R$ 的小邻域，$d=|an-bm|\ll R$，
$$
           L_0(an,bm)=p(R)^2 A(d)\big[
                 1+O((d/R)^\eta+|a-R|/R+|b-R|/R)\big].            \tag{2}
$$
具体地，把中心化短磁对在 $d$ 级外预测，模至多 $C G(d)$，向 $R$ 级传递用[热秩一][rank]，首项为磁对热荷 $A(d)$ 乘弦中点处热插入，误差至多 $C G(d)p(R)(d/R)^\eta/p(d)$。球心热点另付 $C p(R)$。首项热二点从中点距换到 $R$ 用[差分 (1)][diff]。这些操作先在原格再过实际分离点极限，见[热荷稿第 2 节](thermalmetric.md)的同一比值单位。

取 $0<\delta<1$ 很小但固定，令
$$
        \eta_*=\delta_{1}+\delta_{-1}-2\delta_0
             -\delta^{-2}(\delta_\delta+\delta_{-\delta}-2\delta_0),
   \qquad \nu_t=\int \mu_{R+ut}\,d\eta_*(u).
$$
$\eta_*$ 的零至三阶矩全为零。取 $t=\epsilon R/\ell$，$\epsilon$ 稍后固定。记 $D_t=p(R)^2 A(t)(t/R)^2$。证明
$$
       |\mathcal B(\mu_R,\nu_t)|\ge c D_t,\qquad
       0\le\mathcal B(\nu_t,\nu_t)\le C D_t .                       \tag{3}
$$

写 $v=R\sqrt{2-2z}$，则 $|dz|=v\,dv/R^2$。在 $v\ge M t$，$M\ge4$ 时，对 $\nu_t$ 那一侧作四阶 Taylor 余项，由[全空间补偿稿 (3)](gygap.md)，各自的尾折合至多
$$
       C_\delta\int_{Mt}^{2R}p(R)^2 A(v)(t/v)^4v\,dv/R^2
                    \le C_\delta M^{\rho-2}D_t .
$$
另一侧若也有试探只用总变差。$v\le M t$ 内仅用绝对值就付 $C_{\delta,M}D_t$，故 (3) 第二式已证。

对第一式，固定 $M$，在 $v\le Mt$ 内用 (2)，并把真实距离
$\sqrt{u^2t^2+(1+ut/R)v^2}$ 换成 $\sqrt{u^2t^2+v^2}$。代价为 $O_{\delta,M}(\epsilon^{\eta'})D_t$，由 $|a A'(a)|\lesssim A(a)$ 和 (2) 取某个 $\eta'>0$。$P_\ell$ 换成一还付 $C_{\delta,M}\epsilon^2D_t$，因多项式 Markov 界给 $\sup|P_\ell'|\le\ell^2$。因此主项是
$$
          -\frac{p(R)^2}{2R^2}
             \int_0^{Mt}\int A(\sqrt{v^2+u^2t^2})\,d\eta_*(u)\,v\,dv .
$$
对每个 $u$ 作根式换元。上端相对于 $Mt$ 多出的积分为
$\tfrac12 u^2 t^2 A(Mt)+O(t^2 A(Mt)M^{-2})$，首项消去，余项计到总费用仍是 $O_\delta(M^{\rho-2})D_t$。下端恰给
$$
          \frac{p(R)^2}{R^2}\left[
               \int_0^t A(w)w\,dw
                -\delta^{-2}\int_0^{\delta t} A(w)w\,dw\right].
$$
第一项至少为 $c D_t$，第二项至多 $C\delta^\gamma D_t$。先取小 $\delta$，再取大 $M$，最后取小 $\epsilon$，就有 (3) 的严格下盖。

由半正定空间的 Cauchy 不等式，
$$
               -b_\ell(R)=\mathcal B(\mu_R,\mu_R)
                      \ge\mathcal B(\mu_R,\nu_t)^2/
                                   \mathcal B(\nu_t,\nu_t)
                      \gtrsim D_t .
$$
吸收固定 $\epsilon$ 的费用得 (1)。这一步用其它半径的有号探针排除了**同一半径**任意低阶偶然失去响应。单靠高频渐近或有限点阵上的严格负性不能排除这种缺失。

## 3　迹和无法抵消的部分

由于 $\sum_{\ell\ge1}(2\ell+1)|b_\ell|<\infty$，按加法定理球谐展开一致收敛。对角零给
$$
                 b_0(R)=\sum_{\ell\ge1}(2\ell+1)|b_\ell(R)|.
$$
若对球面各向异性磁源的平方作非负混合，每份先取零均值，则除非这份加权谱总量同时消失，否则中心热响应不能消去。正径向热表在磁球**球心**以外一般已不满足同一正交条件，本结论也没有把正负两个热表的差替换成非负混合。它尚未给出 C 所需的临界尺度流方向。

[rank]: ../../20261211-tangent-uniqueness/thermal/rank.md
[diff]: ../../20261213-single-source-dynamics/work/difference.md
