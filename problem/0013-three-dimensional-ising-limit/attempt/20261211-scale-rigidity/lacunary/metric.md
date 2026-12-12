# 分段有号线的长度二阶式与共同得分

采用[平行线转移 (1)–(6)](parallel.md)、[两端比值 (1)–(6)](ratio.md)及其候选输入。固定 $a=t_0<t_1<\cdots<t_n=b$，$j$ 段平行线强度向量为 $d_j$，位置集合固定。记 $S_j(t)=e^{-t A_j}$ 为对应的有源转移，$I_j=(t_{j-1},t_j)$，$\ell_j=t_j-t_{j-1}$。向量幅度可有任意符号。

## 长度与边际

取任意实数 $\eta_j$，邻域内的速度为 $1+s\eta_j>0$。令
$$
     Z(s)=\left\langle 1,\ \prod_{j=1}^n S_j((1+s\eta_j)\ell_j)
                                    \,1\right\rangle,\qquad
                \Phi(s)=\log Z(s),\qquad Z=Z(0).
$$
乘积按 $j$ 从左到右排列。用 $l_t^s,r_t^s$ 表从左、右端常数一出发，将时间表切在 $t$ 时该半边的转移作用值。每个 $t$ 都是原表中的标签，实际长度已在相应半段乘 $1+s\eta_j$。因此
$$
                p_t^s=l_t^s r_t^s/Z(s)
$$
是该标签上的面密度。省略 $s$ 指 $s=0$。按[平行线稿](parallel.md)的联合面分布，在 $s=0$ 用 $X_t$ 表这一时刻的整面状态，期望记为 $\mathbb E_*$。只用有限个时刻的二次配对及其完备化。记 $\mathscr H$ 为所有
$$
            W(X_t)-\mathbb E_* W(X_t),\qquad
                    a\le t\le b,\quad W\text{ 有界可测}
$$
的闭线性张成。存在唯一 $R_\eta\in\mathscr H$，使
$$
      \mathbb E_*[R_\eta\mid X_t]
                 =\left.(\partial_s\log p_t^s)\right|_{s=0}(X_t)
                        \qquad(a\le t\le b).                       \tag{1}
$$
它对 $\eta$ 线性。这里仅要求所有单时刻投影同时满足 (1)。

置 $v_t=\tfrac12\log(l_t/r_t)$，$\mathcal B_t$ 表[两端比值稿](ratio.md)中用 $l_t,r_t,A_j$ 定义的半内积，$t\in I_j$。沿用 $\eta(t)=\eta_j$。则
$$
 \boxed{\begin{aligned}
     c_j&=2\int_{I_j}\mathcal B_t(v_t,v_t)\,dt\\
        &=-\frac1Z\int_{I_j}\langle A_j l_t,r_t\rangle\,dt
               -\left[\int p_t v_t\,d\pi\right]_{t_{j-1}}^{t_j}
                                           \ \ge0,\\
     \|R_\eta\|_2^2&=\Phi''(0)+\sum_j\eta_j^2 c_j .
 \end{aligned}}                                                     \tag{2}
$$
若第一段非零且相邻强度向量互异，则 (2) 末行是 $\eta$ 的严格正定型。所有结论对同时给每个 $A_j$ 加同一常数不变，以下在需要时这样使其非负。

取所有速度增量 $\eta_j=1$，记 $J(q)=\sqrt q\, I_X(h^{q^{-1/2}})$，按[实伸长线稿](rod.md)取原同轴扣除。此时有
$$
 \boxed{\quad
     -4J''(1)=\|R_{\boldsymbol1}\|_2^2
                +\tfrac12\left(\operatorname{Ent}(p_a\pi\mid\pi)
                        +\operatorname{Ent}(p_b\pi\mid\pi)\right).
       \quad}                                                       \tag{3}
$$
特别当区间从非零段开始，合并连续同幅相邻段后，任一非零线表的二阶曲率严格超过端点修正。可在任意伸长后的表上用同一等式。这里的证法不需要给点源写出未扣除的体磁场密度。

## 准备

写 $\lambda_t=\partial_s l_t^s|_0$，$h_t=\partial_s r_t^s|_0$，$k_t=h_t/r_t$。这里 $h_t$ 是右权导数，区别于 (3) 中的线窗表。由[正密度 (2)](parallel.md)，$l_t,r_t$ 及倒数一致有界，且 $s$ 在零附近时仍如此。各段开区间上有
$$
 \begin{gathered}
          \dot l=-A l,\qquad \dot r=A r,\\
          \dot\lambda=-A\lambda-\eta A l,\qquad
                         \dot h=A h+\eta A r .
 \end{gathered}                                                     \tag{4}
$$
点表时间标签微分，$A=A_j$。正长度内的算子域和时间微分直接由谱定理得到。各量 $l,r,\lambda,h$ 在闭区间按 $L^4$ 连续，由[平行线稿 (4)](parallel.md)及 $t A S(t)\to0$ 在 $L^4$ 的强收敛。分段开区间上它们按 $A$ 图范数连续，各自对长度的二阶导数也按二次空间连续至两端，使用 $(t A)^2 S(t)\to0$ 强收敛即可。对任一固定段，$\|A l_t\|_2+\|A r_t\|_2$ 在段内时间可积，由[跨段估计 (5)](parallel.md)。故下文可先在各段内部求导，再利用端点连续和积分上盖恢复闭区间。

先求 (2) 中的 $c_j$。由 (4) 及[两端比值 (1)](ratio.md)，
$$
       \partial_t\int p_t v_t\,d\pi
           =-Z^{-1}\langle A l_t,r_t\rangle
                                  -2\mathcal B_t(v_t,v_t) .
$$
第一项来自对数的微分，第二项来自密度的微分。这即前两行，并给出积分有限性。下文所有含有比值的积分微分均可用固定正下盖和 $L^4$ 连续性，两个 $L^4$ 因子与一个二次导数配对即可。

## 未来条件均值

先取 $Y=\sum_i W_i(X_{s_i})$，这里 $s_i$ 表有限组观察时间，面函数可取在 $L^4(\pi)$ 中。截断逼近允许这样扩大。$F_t$ 为仅含时间 $t$ 后观察项的和给定 $X_t$ 后的预测，在每个观察时刻用 $F_{t-},F_{t+}$ 分别表示含该项与略去该项的版本。由转移的条件分隔，
$$
        g_t=r_t F_t,\qquad \dot g=A g
$$
在两类分割点之间成立，$F_{s_i-}-F_{s_i+}=W_i$。无观察时刻的强度变动处取连续值。$F_{b+}=0$，$F_{a-}$ 是 $Y$ 对初端的预测，未放观察项的端点也用同一约定。

对 $\int p_t F_t^2$ 逐段微分，得到
$$
        \partial_t\int p_t F_t^2\,d\pi=2\mathcal B_t(F_t,F_t).
$$
这是[两端比值 (1)](ratio.md)取 $g=h$。各次跃降量为 $\mathbb E_*[W_i^2+2W_i F_{s_i+}]$，合计恰是 $\mathbb E_*Y^2$。故
$$
       \operatorname{Var}_*Y=
           \operatorname{Var}_{p_a\pi}(F_{a-})+
                             2\int_a^b\mathcal B_t(F_t,F_t)\,dt .   \tag{5}
$$
非负性和每个端点的连续性已经给出积分有限性。

以 $p_t^{[1]}=\partial_s p_t^s|_0$，同样计算
$$
       \partial_t\int p_t^{[1]} F_t\,d\pi
                            =2\mathcal B_t(k_t-\eta(t)v_t,F_t).
$$
具体地，$p_t^{[1]} F_t=(\lambda_t g_t+l_t h_t F_t)/Z-\Phi'(0)p_t F_t$。最后一项积分不随时间变动。第一项微分后由 (4) 只留 $-\eta\langle A l,g\rangle/Z$，第二项中 $\eta A r$ 给 $+\eta\langle A r,lF\rangle/Z$，合起来为 $-2\eta\mathcal B_t(v,F)$。其余四项给 $2\mathcal B_t(k,F)$。对跃降求和，得
$$
 \begin{aligned}
   \sum_i\int p_{s_i}^{[1]} W_i\,d\pi
       ={}&\operatorname{Cov}_{p_a\pi}(k_a,F_{a-})\\
         &+2\int_a^b\mathcal B_t(k_t-\eta(t)v_t,F_t)\,dt .           \tag{6}
 \end{aligned}
$$
这里用 $l_a^s=1$。下节给出右端全段可积性。

## 长度导数与得分范数

在 (5) 的微分中把 $g_t$ 换成 $h_t$，由 (4) 多出 $\eta A r$，因而
$$
        \partial_t\int p_t k_t^2 d\pi
           =2\mathcal B_t(k_t,k_t)
                       +2\eta(t)\langle A r_t,l_t k_t\rangle/Z .
$$
末项由准备段可积，故 $k_t$ 也有有限的时间平方积分。令
$$
       D_\eta=\operatorname{Var}_{p_a\pi}(k_a)
             +2\int_a^b \mathcal B_t(k_t-\eta(t)v_t,k_t-\eta(t)v_t)\,dt .
$$
用 $k_b=0$ 积分上式，交叉项用[两端比值 (1)](ratio.md)，得到
$$
           D_\eta=-\Phi'(0)^2
                 -\frac2Z\int_a^b\eta(t)\langle A l_t,h_t\rangle\,dt
                 +\sum_j\eta_j^2 c_j .
$$
中间的积分乘 $-2$ 即 $Z''(0)$。确实令 $h_t^{[2]}=\partial_s^2 r_t^s|_0$，则 $\partial_t\langle l_t,h_t^{[2]}\rangle=2\eta\langle A l_t,h_t\rangle$，端点值分别为 $Z''(0)$ 和零。因此 $D_\eta=\Phi''(0)+\sum_j\eta_j^2c_j$。

(5)–(6) 及 Cauchy 表明，左边的边际导数泛函可在 $\mathscr H$ 连续延拓，范数平方至多 $D_\eta$。用 Riesz 代表得到 (1)。为得范数等号，需证明 (6) 的右侧向量可用 (5) 的输入逼近。

## 用有限个面读数逼近

目标是使 $F_{a-}=k_a$ 并使 $F_t$ 在积分半范数下趋近 $k_t-\eta(t)v_t$。先在每段只取紧含的闭子段，其余部分指定 $F_t=0$。由于 $D_\eta$ 有限，删掉部分的费用可任意小。令
$$
              g_t^*=h_t-\eta_j r_t v_t
$$
在一枚保留子段上。由[两端比值 (5)](ratio.md)和 (4) 的正时间正则性，$g_t^*$ 按 $\operatorname{Dom} A_j^{1/2}\cap L^4$ 连续。将该子段细分，在每个小段 $(\sigma,\tau)$ 上指定
$$
           g_t=S_j(\tau-t)g_\tau^*,\qquad F_t=g_t/r_t .
$$
因半群在这两个空间上强连续，$g_t-g_t^*$ 的交范数一致趋零。按[两端比值 (4)](ratio.md)，由于 $\|A_j r_t\|_2$ 在保留子段上有界，这给所需积分半范数收敛。

所有这些指定均由有限组实际观察项给出。在每个细分点及保留段边界设置 $W=F_{t-}-F_{t+}$，终点外值为零，初端另置 $F_{a-}=k_a$。这些差均在 $L^4$，逆向递推即给指定的 $F$。由 (5) 所得方差趋于 $D_\eta$，(6) 的值也趋于 $D_\eta$。故代表的范数平方恰为 $D_\eta$，证明 (2) 末行。

## 严格性与共同速度

假设第一段非零，相邻强度向量互异，且 $\eta\ne0$。设 $I_j$ 为最早速度增量非零的一段，$\sigma=t_{j-1}$。若 $R_\eta=0$，则 $p_t^{[1]}=0$ 对所有 $t$ 成立。因为 $l^\cdot_\sigma$ 不随伸长参数变化，$\lambda_\sigma=0$，所以 $h_\sigma=\Phi'(0)r_\sigma$。从右侧看，右权和其长度导数仍距下一分割点有正时间，故
$$
     \|h_t-\Phi'(0)r_t\|_2=O(t-\sigma)
                                      \quad(t\downarrow\sigma).
$$
由 $p_t^{[1]}=0$ 和正上下界，$\|\lambda_t\|_2=O(t-\sigma)$。但
$$
           \lambda_t=-\eta_j(t-\sigma) A_j S_j(t-\sigma)l_\sigma .
$$
谱定理迫使 $l_\sigma\in\operatorname{Dom} A_j$。它在第一段时是无源的常数一，否则已在前一段的算子域里。两者都违背[不同强度域分离 (6)](parallel.md)，因为 $l_\sigma$ 非零。

最后取 $\eta_j=1$。有 $-\int_a^b\langle A l_t,r_t\rangle dt/Z=\Phi'(0)$，可由 (4) 对 $\langle l_t,h_t\rangle$ 积分得到。两端的 $p_t v_t$ 之差为 $\log Z$ 加两份相对熵之半。故
$$
        \|R_{\boldsymbol1}\|_2^2
                  =\Phi''(0)+\Phi'(0)-\Phi(0)
                         -\tfrac12\sum_{t=a,b}\operatorname{Ent}(p_t\pi\mid\pi).
$$
由 $J(q)=-\sqrt q\,\Phi(q^{-1/2}-1)$ 得 (3)。若统一平移了谱底，$J$ 只多一个不随 $q$ 变动的常数。即使没有共同的初始无源型域，等式中也没有发散的同轴二次项。
