# 给定真实信号后，预知标签所需的条件熵

沿用[终端稿](terminal.md)的 $D,\Xi,F,m_t,r_t,Q$。盒体积为一。也可直接用[原格配平记录](../clock/window.md)的有限表，位置取细胞，所有空间积分按细胞体积求和。下面的不等式对任意终时和任意网格成立。在极限上只用固定时段的传递与相容延拓。对数为自然对数。

## 有限值记录

令 $\Gamma$ 是完整配平记录中任一有限值函数。记 $\mathcal L_s=\mathcal Z_s\vee\sigma(\Gamma)$，相应的两项标记为
$$
 a_s^\Gamma=E[a_\infty\mid\mathcal L_s],\qquad
 b_s^\Gamma=E[b_\infty\mid\mathcal L_s].
$$
这些是随机测度。在有限时刻有密度，因为对每一取值 $j$，$E[\mathbf1_{\Gamma=j}a_\infty\mid\mathcal Z_s]\le a_s$，另一项一样。记 $m_s^\Gamma=a_s^\Gamma+b_s^\Gamma$，$L_s^\Gamma=m_s^\Gamma(\overline D)=E[F^2\mid\mathcal L_s]$，以及
$$
 r_s^\Gamma=\frac{a_s^\Gamma}{m_s^\Gamma}
           =E_Q[r\mid z,\mathcal L_s].
$$
零分母处按零处理。这里 $r_s$ 仍用未预知 $\Gamma$ 的原协议。则任取 $l\ge0$，
$$
 \boxed{\quad
 E\int_l^\infty\!\!ds\int_D
    \frac{(m_s^\Gamma(z))^2}{L_s^\Gamma}
    \frac{(r_s^\Gamma(z)-r_s(z))^2}{r_s(z)^2+(1-r_s(z))^2}\,dz
             \ \le\ 2 H(\Gamma\mid\Xi,\mathcal Z_l).\quad}          \tag{1}
$$
左侧用真实律，$H$ 是离散条件熵。若只在有限时刻 $T$ 计算，$\Gamma$ 可只读至 $T$，上限即取 $T$。给定两份信号后仍须支付的代价是本式的要点。仅看标签与层别的互信息至多为 $\log2$，不能替代右侧。

记 $J_s^\Gamma=E_Q\min(r_s^\Gamma,1-r_s^\Gamma)$，预知 $\Gamma$ 只会降低这个最小误判率。由 $\min(x,1-x)$ 的 Lipschitz 界和 Cauchy，
$$
 \boxed{\quad
 A\int_l^\infty (J(s)-J_s^\Gamma)^2 ds
                         \le 2 H(\Gamma\mid\Xi,\mathcal Z_l).\quad}    \tag{2}
$$
具体地，误判率的差至多 $A^{-1}E\int m_s^\Gamma|r_s^\Gamma-r_s|$，再以 $E L_s^\Gamma=A$ 及体积一作 Cauchy。若只关心确定集合 $B\subset D$ 内的未归一误判质量，即把期望 $E_Q$ 中加入位置在 $B$ 的指示，则 (2) 右侧可再乘 $|B|$。

## 原格有限表的直接证明

先在 $[l,U]$ 取任意有限组有界可预测空间函数 $k_s^j(z)$，每个 $j$ 各用原记录过滤。写
$$
       V_s=p_s X-q_s Y,\qquad dZ_s=V_s\,ds+dW_s .
$$
此处 $W$ 是给定信号后的真生成噪声，按细胞正交坐标阅读。每个 $j$ 在给定 $\Xi,\mathcal Z_l$ 后都满足
$$
 E\left[\exp\left(-F\int_l^U\!\langle k_s^j,dW_s\rangle
                -\tfrac12F^2\int_l^U\!\|k_s^j\|_2^2ds\right)
                                   \mid\Xi,\mathcal Z_l\right]\le1 .
$$
按 $\Gamma=j$ 的条件概率做 Jensen，指数内的条件期望至多为该概率的负对数。对 $j$ 合并后得
$$
 E\left[-F\int_l^U\!\langle k_s^\Gamma,dW_s\rangle
              -\tfrac12 F^2\int_l^U\!\|k_s^\Gamma\|_2^2ds\right]
                         \le H(\Gamma\mid\Xi,\mathcal Z_l).           \tag{3}
$$
含随机上标的积分表示先对每个 $j$ 积分再选值，不作预见随机积分。将 $dW$ 换成 $dZ-V\,ds$。$\int k_s^\Gamma dZ_s$ 由完整记录决定，$E_\infty F=0$，故其项消失。余下的线性泛函为
$$
 E\int_l^U\!\!ds\int_D k_s^\Gamma(z)
                 [p_s a_s^\Gamma(z)-q_s b_s^\Gamma(z)]\,dz ,
                                                                     \tag{4}
$$
二次代价中的 $F^2$ 可换成 $L_s^\Gamma$。对所有 $k_s^j$ 优化，(4) 内方括号为
$$
    m_s^\Gamma (r_s^\Gamma-r_s)/\sqrt{r_s^2+(1-r_s)^2}.
$$
所以得到 (1)。更具体地，对事件 $\Gamma=j$，令
$$
 \alpha_s^j=E[\mathbf1_{\Gamma=j}a_\infty\mid\mathcal Z_s],\quad
 \beta_s^j=E[\mathbf1_{\Gamma=j}b_\infty\mid\mathcal Z_s],\quad
 L_s^j=E[\mathbf1_{\Gamma=j} F^2\mid\mathcal Z_s].
$$
每项在测试上的配对都是原过滤鞅。可取左极限版本，对 $ds$ 积分相同。先以 $k_s^j=(p_s\alpha_s^j-q_s\beta_s^j)/(L_s^j+\epsilon)$ 截断到 $[-M,M]$，再送 $\epsilon\downarrow0,M\uparrow\infty$，获得最优值。优化也适用于 $U$ 以后才读完的标签。

## 传给场律

在[终端稿的相容空间](terminal.md)中，只用 (3) 化简后的 (4) 及二次代价传递，不在随机粗糙乘子下定义 $pX$。先取 $\Gamma$ 由某个有限记录时刻 $T\ge U$ 的整段路径决定，$k_s^j$ 取可预测阶梯过程，空间上连续。用共同布朗参考律下[张量稳定性 (8)–(9)](../limit/transport.md)，(4) 可写成
$$
   E\int_l^U\!\!ds\int_D k_s^\Gamma(z)
                            [p_s a_T(z)-q_s b_T(z)]\,dz .
$$
这里同一有界的路径函数在所有格上读同一份参考记录。$k_s^j$ 在有限表取细胞平均即可。由张量依概率收敛、乘子有界和 $E_T F^2$ 的高阶矩界，等式左右的相应代价都传递。$\Gamma$ 无需在路径空间上连续，因为参考记录未变，记录密度在 $L^1$ 中收敛。

右侧条件熵用上半连续性。对 $\Gamma$ 的每个取值、$\Xi$ 的任意有限个连续测试，及 $\mathcal Z_l$ 的任意有限个坐标，联合律收敛可由固定的记录有界函数与各阶张量配对及指数矩决定性得到。有限标签的条件熵是用这些有限坐标的有界连续分数作指数归一预测时，平均负对数似然的下确界。确实，先把真条件概率与均匀分布混合一小量，再取对数，按有界可测函数的 $L^1$ 逼近与条件鞅收敛即可。故条件熵上极限至多为真值。若有限表中另有未进入这些读数的信号坐标，则撤去这些条件只增大右侧，方向相同。

一般 $\Gamma$ 用有限时刻记录的有限值函数以错误概率趋零来逼近。对固定 $k_s^j$，(4) 的误差用 $Q$ 下的标签错误概率控制，后者由 $E_\infty F^2$ 可积而趋零。条件熵的差由有限字母表上的误判概率控制。最后对有界可预测测试优化。空间上的测度鞅 $\alpha_s^j,\beta_s^j$ 可先在可数连续测试上取可预测版本，再用空间二幂格平均及微分定理得到 $ds\,dP\,dz$ 几乎处处的可预测密度。阶梯过程与连续空间函数的有限线性和在 (4) 的线性代价和二次代价的有限支配测度下均稠密，即可按有限表的截断论证优化。令 $U\uparrow\infty$ 得 (1)。

## 两个检验

* 若 $\Gamma$ 同时是完整记录和 $(\Xi,\mathcal Z_l)$ 的函数，则 $r_s^\Gamma=r_s$ 在 $Q$ 下几乎处处成立，$s\ge l$。先对几乎每个 $s$ 用 (1)，再用右连续鞅版本延到每个时刻。在 $s=l$ 时也可直接在 (4) 中用右侧熵为零及测试的右极限。以 $l=0$ 为例，终端方向若本身可由场样本和位置共同读出，**还须**能用这类公共标签函数在 $Q$ 下逼近，才能从本结论推出方向没有变化。仅有两个版本在普通体积下相同不足以转到可能奇异的 $Q$。
* 若 $\mathcal B$ 是 $N$ 块的确定分割，$T\le\infty$，令 $\Gamma$ 记录每块的 $a_T(B)-b_T(B)$ 的符号，零时选正。记 $J_\mathcal B(T)=A^{-1}E\sum_{B\in\mathcal B}\min(a_T(B),b_T(B))$。用 $\Gamma$ 作标签的误判率等于此值。故对任意 $l<t$，
  $$
   \frac{1}{t-l}\int_l^t J(s)\,ds
      \le J_\mathcal B(T)+
           \sqrt{\frac{2H(\Gamma\mid\Xi,\mathcal Z_l)}{A(t-l)}}
      \le J_\mathcal B(T)+\sqrt{\frac{2N\log 2}{A(t-l)}} .          \tag{5}
  $$
  完整记录下的分割可随 $T$ 变化。若有一个比全部分割标签更省的编码，(1)–(2) 只计编码在给出原场后的剩余条件熵。

目前未证明实际原格上有足够省的编码。直接取全细胞标签需约 $N$ 的费用，仍然不够抵消[中间尺度 (1)](../clock/window.md)的历史损失。
