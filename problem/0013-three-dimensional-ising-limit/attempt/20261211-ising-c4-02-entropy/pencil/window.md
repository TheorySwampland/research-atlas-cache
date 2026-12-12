# 接触波上紧剖面的临界角阶

ising-02，Lacia。采用[图解析上盖 (1)](upper.md)及其候选输入。位置与自旋异号的额外结论还用[右半平面延拓](strip.md)。允许不变测度质量无穷，未用角压力式。这里是 $Z=Z_0$ 上的读数。[固定压力的七次角尾](../audit/fixed.md)则使用 $Z_1$ 和另一组上游，本页不声称这两个结论互相包含。

## 结论

物理质量记为 $M$，谱变量为 $m$，自旋为 $S$。用
$$
       K=2M|S|/(1+M^2),\qquad
       \mathcal V=\operatorname{Dom}M\quad\text{取质量图范数}.
$$
取 Schwartz 函数 $g$，$g(0)=0$。假设 $\int x^i g(x)dx=0$ 于 $0\le i<l$，其中 $l\ge0$ 是整数。置 $Tg=\mu(g)Z$，$s=5/2+l$。则
$$
   \boxed{\begin{aligned}
       \|\mathbf1_{K>R}Tg\|_{\mathcal V}
            &=o(R^{-s}),\\
       \|K^s M^\alpha Tg\|_2
            &\le C_{g,\alpha}\|d\|\qquad (0\le\alpha<1),\\
       \|K^s M(\log(2+M))^{-(1+\epsilon)/2} Tg\|_2
            &\le C_{g,\epsilon}\|d\|\qquad (\epsilon>0).
   \end{aligned}}                                                   \tag{1}
$$
第一行对每一固定模型取极限，且对所有 $R\ge1$ 有 $C_g R^{-s}\|d\|$ 的统一上盖。常数只用有限份剖面半范数及所列参数。这里没有在完整图范数声称无损的 $s$ 阶角矩。

## 一个倍率环

用 $g(x)=\int\widehat g(p)e^{ipx}dp$，则
$$
      Tg=-\int_{\mathbb R}\widehat g(p)N_p\,dp,
             \qquad N_p=\mathscr R(p)U_p .
$$
第一式由 $g(0)=0$ 及交换谱的紧长度截断，且 $\|N_p\|_{\mathcal V}\lesssim(1+|p|)\sqrt{|p|}\|d\|$，图积分绝对收敛。先看 $p>0$，负侧由反射。令 $r$ 遍历正二幂，取固定光滑分割 $\chi(p/r)$，支在 $1/2\le p/r\le2$。相应积分项记 $I_r$，忽略总负号。写
$$
  K_r(m,j)=\frac{2rm|j|}{r^2+m^2},
   \qquad U_{rt}(m)=U_t(m/r),\qquad 1/2\le t\le2 .
$$
固定整数 $N>s+1$。取
$$
    A_j(n)=\sum_{a=0}^N \int_{1/2}^{2}
          \big\|\mathbf1_{\{S=j\}}\mathfrak r\,\partial_t^a U_t(n)\big\|dt .
$$
则
$$
       \sum_j\int_0^\infty(1+n^2) A_j(n)^2dn\le C_N\|d\|^2 .        \tag{2}
$$
确实[共同解析上盖](upper.md#结论)与伸缩给该实段的每一固定阶导数界。分量及其导数可在 $dn\,dt$ 上选择共同代表。逐质量的分部也可先限质量及自旋紧带，在 Hilbert 空间中完成。

第 $j$ 行相位为 $e^{-2ij\arctan(m/(rt))}$。$j\ne0$ 时，相位角的一阶 $t$ 导数模与 $K_r$ 可比，各阶导数模至多 $C_a K_r$。故在 $K_r\ge1$ 的部分分部 $N$ 次，在其余部分直接取范数。对任意固定 $L$，有
$$
     \|(I_r)_j(m)\|
          \le C_{g,N,L} r^{1+l}(1+r)^{-L}
                   (1+K_r(m,j))^{-N} A_j(m/r).                     \tag{3}
$$
此处用 $\widehat g(rt)$ 及其固定阶 $t$ 导数在小 $r$ 为 $O(r^l)$，大 $r$ 迅降。$j=0$ 被 $K^s$ 消去。

## 临界指数的求和

下文 $K=K_1(m,j)$，$P_R=\mathbf1_{R<K\le2R}$。先处理 $r\ge1$ 及 $r<1,m<r$。前者 $K\le rK_r$，后者 $K\le2rK_r$。用 (3) 和换元 $m=rn$，$K^s$ 加图权后的各项范数至多
$$
          C_g r^{s+3/2+l}(1+r)^{1-L}
                 \left(\sum_j\int(1+n^2)A_j(n)^2dn\right)^{1/2}.
$$
取 $L$ 足够大可绝对求和。若加 $P_R$，还可将右边限制到 $|j|>R$，因 $K\le|j|$。

现取 $r<1,m\ge r$。记 $\eta(z)=z^s/(1+z)^N$。对于任意所需的非负质量权 $b(m)$，(3) 给
$$
   b(m) K^s\|(I_r)_j(m)\|
       \lesssim_g q_b(m)\eta(K_r(m,j))\,
                    r^{-1/2}(m/r) A_j(m/r),
       \qquad q_b(m)=\frac{b(m)m^{2s-1}}{(1+m^2)^s} .             \tag{4}
$$
确实 $K/K_r=(r^2+m^2)/(r(1+m^2))\le2m^2/(r(1+m^2))$，$r^{1+l-s}=r^{-3/2}$。此处 $5/2+l$ 正好给出 (4) 的二次等距尺度。

对每个 $m,j$，$r\le m$ 时 $K_r$ 与 $r|j|/m$ 可比，故 $\sum_{r\le m}\eta(K_r)$ 一致有界。在 (4) 右端对 $r$ 用加权 Cauchy，再把余下的 $\eta$ 以常数控制。对任一角窗 $P$，换元 $m=rn$ 得
$$
 \begin{split}
  &\left\|b(M)P K^s
         \sum_{r<1}\mathbf1_{M\ge r}I_r\right\|^2\\
     &\quad\lesssim_g
        \sum_j\int_1^\infty n^2 A_j(n)^2
                  \sum_{r<1}|q_b(rn)|^2 P(rn,j)\,dn .              \tag{5}
 \end{split}
$$
对应 $b(m)=m^\alpha$、$0\le\alpha<1$ 或 $b(m)=m(\log(2+m))^{-(1+\epsilon)/2}$，小端 $q_b$ 有正幂，大端分别由 $m^{\alpha-1}$ 和对数负幂控制。因此对 $P=1$，最内层二幂和有统一上盖，得 (1) 末两项。严格地可先对有限分割作估计，然后由图收敛和谱截断消去有限和。

若取 $b(m)=\sqrt{1+m^2}$，则 $q_b\le1$。对 $P=P_R$，固定 $n,j$ 时，$K(rn,j)$ 与 $|j|\min(rn,1/(rn))$ 可比，所以只有至多绝对常数个二幂 $r$ 能进入该环，且必有 $|j|>R$。由 (2)、(5) 得
$$
     R^s\|P_R Tg\|_{\mathcal V}
         \lesssim_g\left(\sum_{|j|>R}
                         \int (1+n^2) A_j(n)^2dn\right)^{1/2}.
$$
负参数侧可将右边加上相反行的同一量，在绝对自旋和中已等价。对 $R,2R,4R,\ldots$ 求和，证得 (1) 首行和统一上盖。

## 位置与自旋异号

在 $x>0$，$\mathbf1_{S\le0}\mu(dx)Z$ 有图值密度 $h(x)$，全纯到 $\Re x>0$。在闭角区 $|\arg x|\le\pi/2-\delta$ 内，
$$
       \|M^a h^{(l)}(x)\|
          \lesssim_{\delta,l}
              |x|^{-3/2-a-l}\|d\|\qquad(a=0,1).
                                                                    \tag{6}
$$
而且对每个 $x$，$h^{(l)}(x)$ 替代 $Tg$ 满足 (1) 的三项，常数在 $\Re x>0$ 的紧片上一致，$s=5/2+l$。位置负侧用反射。与 06 [异号密度](../../20261211-c4-06-exterior-response/light/opposite.md)及[应力行补回](../../20261211-c4-06-exterior-response/light/current.md#补回两个方向)相比，这里限于 $Z_0$，给出不含剪切谱系数的上盖与高角阶。

证明时对 $x>0$，将 Fourier 反演的正负 $p$ 半轴分别转到下半平面的两条射线，方向 $-\alpha,-\pi+\alpha$，$0<\alpha<\pi/2$。设两条射线按从左到右定向，合记为 $\Gamma$。则
$$
     h(x)=-\frac1{2\pi}\int_\Gamma e^{-ipx}
                     \mathbf1_{S\le0}\mathscr R(p)U_p\,dp .
$$
在投影行上 $\mathscr R(p)$ 的相位因子模至多一。$U_p$ 用[全半平面延拓](strip.md)，负侧用 $U_p=\mathfrak r U_{-p}$，沿射线由实伸缩得 $\|M^a U_p\|\lesssim_\alpha |p|^{a+1/2}\|d\|$。这条伸缩等式先在实轴验证，再由全纯唯一性用于射线。严格转动围道时先对支在正半轴的紧支光滑 $g$ 作配对，其 Fourier 变换在下半平面迅降。小圆弧由 $O(|p|^{1/2})$ 去掉，大圆弧由迅降去掉。也可先作有限自旋和质量截断再由同一上盖解限。给定上述 $x$ 角区，选 $\alpha$ 充分接近 $\pi/2$ 使两射线的指数均以 $e^{-c_\delta |p||x|}$ 衰减。逐次求导与 (6) 由绝对积分得到。

对每一射线的 $p$ 模长环 $r$，相位因子模至多 $\exp(-c_\alpha K_r)$，因为
$$
  \left|\frac{p+im}{p-im}\right|^2
       =1-\frac{4m|\Im p|}{|p-im|^2}.
$$
因此 (3) 仍成立，$l$ 次 $x$ 微分给 $r^l$，而 $A_j$ 改取这条射线固定模长段上向量范数的积分。余下 (4)–(5) 不变。
