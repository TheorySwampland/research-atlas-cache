# 有间隔的多层阵列可达固定正强度

采用[正规阵列](interval.md)的原格与上游输入，另用[空环带传递 (1)–(7)](passage.md)和[局部热浴 (1)–(6)](patch.md)。这里选择一类特殊的观测点阵列。尺度从整表向下编号，一次分成许多相同规模的小块，不同层的分支数逐层增加。得到不带表长对数的全部上集结论。这是一条**原格磁荷**比较，仍未处理无界强度的表。

## 几何和结论

取 $p=2$ 或 $3$，在一个坐标 $p$ 维格面中布点。取整数 $l$ 充分大，使
$$
            p'=\frac{p l}{l+1}>2b,\qquad
             \delta=p l-2b(l+1)>0 .
$$
给一枚充分大的固定整数 $k$。以下整数基数 $D$ 充分大，最后取 $\epsilon$ 充分小，允许依赖该 $k$。任取深度 $m\ge1$。置
$$
 \begin{aligned}
    h_n&=D^{l(n+1)},\quad
    P_n=D^{p l n(n+1)/2},\quad
    N=P_m,\quad m_n=N/P_n,\\
    r_n&=R\,D^{-(l+1)n(n+1)/2},\qquad 0\le n\le m .
 \end{aligned}
$$
$r_m\ge1$。从中心在原点、半径 $r_0=R$ 的盒开始。第 $n<m$ 层每盒用中心半宽 $r_n/2$ 的正方形或立方，沿每轴等分为 $h_n$ 格，取全部格心，逐坐标取整到最近的格点作为下一层中心，半径 $r_{n+1}$。在第 $m$ 层只读各自中心的自旋。记终端点集为 $S$，树上每个结点以其全部后代点集 $P$ 代表。第 $n$ 层共 $P_n$ 份，各有 $m_n$ 点。子块互距至少 $s_n=c r_n/h_n$，其中 $c>0$ 为固定常数，$s_n/r_{n+1}=cD^{n+1}$。选每个 $P$ 内一枚实际站 $c_P$ 作传递中心，$P\subset Q_{2r_n}(c_P)$。

**结论。** 令 $T=N q_R$。若 $T\le\epsilon$，则对于全部只读 $Z_i=\sigma_i+\tau_{ki}$ 的递增实函数，
$$
 \boxed{\qquad
            \alpha(F)\ge c_* k^{-b}\beta(F).
       \qquad}                                                      \tag{1}
$$
常数与深度无关。对任意和表上集 $\mathcal U$，右侧还可加 $c_1\min(u,1-u)$，$u=\Pr(Z\in\mathcal U)$，左侧与原右侧的 $F$ 均取该上集的指标。这里 $\alpha,\beta$ 为[远端两枚磁荷](../extremum.md)。特别地，任取小固定 $t>0$，对每个 $m$ 取使 $N q_R\le t$ 的最小正整数 $R$。则 $T\asymp t$，且 $r_m\ge1$。后者用 $q_R\ge c R^{-2b}$ 和 $p'>2b$，前者由定倍二点比较。因此允许 $N\to\infty$ 时 $N g_R^2$ 保持固定正量级。

## 块内二点和典型表

设 $T_n=m_n q_{r_n}$，有
$$
       T_n\le C T D^{-\delta n(n+1)/2},\qquad
       \max_{i\in P}\sum_{j\in P\setminus\{i\}}G(i,j)\le C T_n .   \tag{2}
$$
第一式为滑动幂。第二式及后续网格估计用到更一般的计数。对 $r_m\le s\le r_n$，$P$ 内任何半径 $s$ 的盒至多有 $C m_n(s/r_n)^{p'}$ 个点。确实，当 $r_{j+1}\le s\le r_j$ 时至多碰一份第 $j$ 层块，再于该块内数第 $j+1$ 层子块，得
$$
          C m_j[h_j^{-p}+(s/r_j)^p]
                      \le C' m_j(s/r_j)^{p'}.
$$
这里 $h_j^{-p}=(r_{j+1}/r_j)^{p'}$。半径更小时无其它点对。因而每个 $i$ 在 $s$ 以内的非对角行和至多为 $C T_n(s/r_n)^{p'-2b}$。上述常数在 $D$ 充分大后与 $D$ 无关。

写 $A_P,B_P$ 如[传递稿](passage.md)。把它们视为块内两份自旋表 $x_P$ 的函数，均只读该块的和表。它们的 $d$-Lipschitz 常数分别至多为 $C$ 和 $C k^b$，由[扩集 (10)](shield.md)。每个非叶块可取一份翻号对称的典型集合 $\mathcal G_P$，在块内两层边际下质量至少为 $1/2$，满足下列三项。

* 每个 $g\in\mathcal G_P$，$|A_P(g)|\le C\sqrt{m_n}$。
* 若 $g\in\mathcal G_P,\ y\ge g$，则 $A_P(y)-A_P(g)\ge c_2 d(g,y)$。翻号后向下也成立。
* 每个子块 $Q$，令 $U=P\setminus Q$，对 $c'=c_Q$ 写
  $$
   R_{P,Q}(v)= E\!\left[
          \lim_{|w|\to\infty}
          \frac{\operatorname{Cov}(\sigma_w,\sigma_{c'}
                                  \mid\sigma_U)}{G(0,w)}
                               \ \bigg|\ Z_U=v\right].
  $$
  当 $g\in\mathcal G_P$，有 $R_{P,Q}(Z_U(g))\ge1-\eta_n$，其中 $\eta_n=\eta_* 2^{-n}$，$\eta_*$ 为预定充分小的固定数。

第一项用[缓冲区 (3)](buffer.md)及 $A_P$ 的 Lipschitz 上盖，例外概率可取 $1/8$。第二项即[分层网格 (5)](net.md)中将 $\lambda$ 置零的版本。该证明只在新点行和上使用几何，将指数 $p-2b$ 换为 $p'-2b$，仍由 (2) 成立；粗网盒数一直按三维计算。其[先平均标签 (2)](marginal.md)的证明在 $\lambda=0$ 时同样有效，需 $k\ge k_0$ 使粗层隐号比较保留正余量。送远时可在每份有限表上取极限，常数不变。取 $T$ 足够小使例外小于 $1/8$。第三项用[梯度熵 (2)](entropy.md)，$R_{P,Q}\in[0,1]$ 且 $E(1-R_{P,Q})\le C T_n$。对所有子块的例外概率之和至多为 $C h_n^p T_n/\eta_n$，由 (2) 在 $D$ 固定后选 $T$ 足够小，可以对全部 $n$ 小于 $1/8$。三项均可翻号取同一集合，第二项在两方向各支付一次例外概率。

再有
$$
      |R_{P,Q}(Z_U(x))-R_{P,Q}(Z_U(y))|
                                 \le C g_{s_n}d(x_P,y_P) .         \tag{3}
$$
给定两份和表后用[隐号扩集耦合 (9)](shield.md)。第一层的期望改动容量至多为 $C d(x_P,y_P)$。每份实际改动距 $c'$ 至少为 $s_n$，故可用[前段稳定性 (4)](interval.md)的任意给值集版本，系数为 $C g_{s_n}$。这里只需那一步的积分式和分环上盖，没有借用其阵列规模限制。

## 两端满足的局部方向条件

在每个非叶块令
$$
 \begin{aligned}
      L_n&=K_* \sqrt{m_n}\,
                       [1+\log(2+T^{-1})+\log P_n],\\
      D_{P,\pm}(x)&=\min_{g\in\mathcal G_P}d^\pm(x_P,g),\qquad
        H_\pm=\bigcap_P\{D_{P,\pm}\le L_n\}.
 \end{aligned}
$$
取 $K_*$ 足够大。按[局部热浴末节](patch.md#块内典型表的单向距离)有 (3) 所需的条件指数矩界，因各块都有空环带。以从粗到细次序列出各块，则该稿 (5) 也成立。确实 $M=C(S)\le C/g_R$，故 $M/\sqrt{m_n}\le C\sqrt{P_n/T}$。当前块及此前各块的 $L^{-1}$ 之和至多 $C P_n/\sqrt{m_n}$，本层有 $P_n$ 块，均由 $\exp[-L_n/(2\sqrt{m_n})]$ 支付。总和可任意小。由同一条件矩界及并界，$H_+\cap H_-$ 有正质量。

固定 $x\in H_+,y\in H_-$，$x\le y$。对第 $n$ 层一块 $P$，令 $d_P=d(x_P,y_P)$。有固定 $K_3,C_3,c_3>0$，对任一非叶块均成立
$$
 \begin{array}{ll}
 d_P\ge K_3 L_n
      &\Longrightarrow\quad
             A_P(y_P)-A_P(x_P)\ge c_3 d_P ,\\[1mm]
 d_P<K_3 L_n
      &\Longrightarrow\quad
          d(w_P,g)\le C_3 L_n
         \quad\text{对某个 }g\in\mathcal G_P
                       \text{ 及所有 }x_P\le w_P\le y_P .
 \end{array}                                                        \tag{4}
$$
取实现 $D_{P,+}(x)$、$D_{P,-}(y)$ 的 $g_x,g_y$，令 $u=d^-(x_P,g_x),v=d^+(y_P,g_y)$。由[缓冲区 (5)](buffer.md)的两段比较，
$$
         A_P(y_P)-A_P(x_P)\ge c_2(u+v)-C L_n .
$$
另从 $g_x$ 到 $g_x\vee y_P$ 用典型下盖。$d(g_x,g_x\vee y_P)\ge d_P-u-L_n$，因为 $x_P,y_P$ 不同的位置必在 $x_P,g_x$ 不同或 $y_P$ 超过 $g_x$ 的位置中。由 $d(y_P,g_x\vee y_P)\le u$ 和 $d(x_P,g_x)\le u+L_n$ 得
$$
        A_P(y_P)-A_P(x_P)\ge c_2 d_P-C'(u+L_n).
$$
取这两式的适当凸组合即得第一行。若 $d_P<K_3L_n$，由 $A_P$ 的振幅上盖及第一份两段比较得 $u+v\le C L_n$，故 $g_x$ 满足第二行。对叶块，$A_P=B_P=Z_i/2$，直接有第一行的增量下盖。

## 递归比较

设 $J=A_S-\lambda B_S$，$\lambda=c_* k^{-b}$，$c_*>0$ 固定充分小。从根块出发比较 $J(y)-J(x)$。遇到 $d_P=0$ 则略过。若 $P$ 是叶块或满足 (4) 第一行，则在这块上一次将 $x_P$ 改为 $y_P$，称为停止块。其余块按任意固定次序递归改各个子块。所取路径一直位于 $x$ 和 $y$ 之间，每个停止块只改一次。

进入某个块 $P$ 时，外部标签已固定为一张和表，记为 $u_P$。以 $c_P$ 为中心，取[传递稿 (1)](passage.md)中的 $d_X,d_Y$，在此记为 $a_P,b_P$。这两项非负，根块为 $1,\lambda$。由 (1) 的上盖，
$$
               b_P\le \lambda+C k^{-2a} T .
$$
要证沿全部访问路径
$$
                                a_P\ge1/2.                         \tag{5}
$$
需继续递归的 $P$ 满足 (4) 第二行。进入其子块 $Q$ 时，$Z_{P\setminus Q}$ 使用的是一份中间表。由 (3) 及 (4) 第二行，该表的 $R_{P,Q}$ 至少为
$$
                            1-\eta_n-C g_{s_n}L_n .
$$
由[空环带 (3)、(5)](passage.md)，再计入 $u_P$ 时有
$$
         a_Q\ge a_P(1-\eta_n-C g_{s_n}L_n)
                            - C_k (cD^n)^{-\nu}                    \tag{6}
$$
对 $n\ge1$。确实 $P$ 外部与 $c_P$ 相距至少 $cD^n r_n$，$b_P b_U$ 项非负可丢。对根块的本步外表为空，无最后的误差。另有
$$
  \sum_{n<m}g_{s_n} L_n
     \le C K_*\sum_{n\ge0} h_n^b \sqrt{T D^{-\delta n(n+1)/2}}
                      [1+\log(2+T^{-1})+\log P_n] .
$$
右边在 $D$ 固定时随 $T\downarrow0$ 一致趋零。先选 $\eta_*$ 小，再取 $D$ 充分大使 (6) 中末项的总和小，最后取 $\epsilon$ 小，由 (6) 得到 (5)。

当 $P$ 停止，在给定这个外表后只改 $P$。由[空环带 (2)](passage.md)、(4) 首行、(5) 和 $B_P$ 的振幅上盖，$J$ 的增加至少为
$$
           \big[c_3/2-C(c_*+k^{b-2a}T)-C_k(cD^n)^{-\nu}\big] d_P .
$$
叶块用 $c_3\le1$，根块仍无最后一项。取 $c_*$ 充分小，$D$ 增大到足够支付非根块余项，$\epsilon$ 再充分小。所有停止块的括号均有同一正下盖。停止块内的改动位置并起来正是全部改动位置，由次可加 $\sum d_P\ge d(x,y)$，求和即得
$$
               J(y)-J(x)\ge c_4 d(x,y)
                            \qquad(x\in H_+,\ y\in H_-,\ x\le y).
                                                                    \tag{7}
$$
各常数的次序可先用 (2) 的一致装箱界固定 $k_0,c_2,c_3,c_4,C_3,c_*$，再由[局部热浴 (5)](patch.md)固定 $K_*$。取定 $k\ge k_0$ 后选 $D$，最后选 $\epsilon$。$B\le C T$ 使各处要求的小行和同时成立。

应用[局部热浴 (4)–(6)](patch.md)即得 (1)。对上集在该式取 $Q$ 为同一上集原像的指标，$d$ 的非零值不小于一，故另得 $c\,u(1-u)$ 的严格余量。

## 限制

此表的点数相对于半径仍要求 $N q_R$ 小，使用了层间间隔，未覆盖无间隔的满维规则点阵。每层分开以后子表自身的 $m_n q_{r_n}$ 快速下降，正是保证 (6) 可求和的地方。在[变基数失配表 (2)](../../transport/skeleton/history.md)所需的另一种几何中，总强度趋向无穷，且向下看各层的强度下降慢。此处的选择不能直接产生那一篇里的历史信息量。
