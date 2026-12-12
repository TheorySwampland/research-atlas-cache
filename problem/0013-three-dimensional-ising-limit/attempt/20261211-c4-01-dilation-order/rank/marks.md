# 连同删域磁化差平方的尾界

ising-01 · Lacia。候选。接[真命中生成树 (1)–(5)](tree.md)，用矩阵树行列式的根次幂凹性和未消去各行的二次预算。此处给包含磁化差平方的上盖，要求非负角在首根前。

## 结论

有限连通零场二体铁磁图，$u\ge0$，$F(u)<1$。沿用[真命中稿](tree.md)的 $K,a,b,c=\Gamma_{ab},L,B,\mu$。置 $D=G-K$，$\Delta_i=q_i-q_i^D$，缺站读数为零，
$$
     X_i=\mathbf1_{i\in K}+\Delta_i^2,\qquad X=\sum_i\mu_i X_i .
$$
有绝对常数 $\epsilon,C>0$，对任意 $m\ge1$，
$$
 \boxed{\quad
   E_*[X\exp(\epsilon\sqrt{X/L})]\le C B,\qquad
          E_* X^m\le C^m(m!)^2 B L^{m-1}.
 \quad}                                                            \tag{1}
$$
这与只计真命中的[指数尾](tree.md#结论)区分使用。对[实际行和 (1)–(5)](mixed.md)，截断高度可换成 $C\log^2(2/\epsilon)$，同稿 (5)–(6) 的 $\delta^{-1/4}$ 相应换为 $\delta^{-1/2}$。原格上按每张固定站表先自由耗尽再送远端的顺序使用。

## 带筛选的树和

固定 $n\ge2$ 枚不同站 $S$，令 $r_i=\sum_{j\in S\setminus\{i\}}\Gamma_{ij}$。对足够小的固定常数 $\eta>0$，定义事件
$$
      \mathcal G_S=
        \left\{X_i>0\ (i\in S),\quad
                             \sum_{i\in S}r_i/X_i\le\eta\right\}.
$$
将证明
$$
 \boxed{\quad
 c E_*[\mathbf1_{\mathcal G_S}\prod_{i\in S}X_i]
       \le C^n\Big(\sum_{i\in S}\Gamma_{ai}\Big)
                 \Big(\sum_{j\in S}\Gamma_{bj}\Big)
                                     \mathcal T_\Gamma(S).
 \quad}                                                            \tag{2}
$$
证明过程中原图可变到任意实角。只在初始图比较 $\Gamma^D\le\Gamma$，从而不在变动后的余图上要求首根前或分母非零。

## 随机消元与角的变化

先用[辅助图 (3)](tree.md#一枚站的消去)，两端权同时乘 $\rho>0$，初始树和记为 $\Theta_0$，各行度数为 $r_i^0=r_i+\rho(\Gamma_{ai}+\Gamma_{bi})$。以下 $i$ 始终指尚未消去的一枚内站。按固定顺序消去，留最后一站作终点。每次在当前站 $k$ 以当前辅助图度数 $r_k^{\rm cur}$ 取
$$
           d=\pm(r_k^{\rm cur})^{-1/2}
$$
等概率独立选符号，在物理图作[单站移角 (4)](tree.md#一枚站的消去)，辅助图去掉 $k$，重新使用新角的协方差。两端间仍不接边。设 $\Theta$ 为一步以前的树和，$\Theta'$ 为此步以后。取 $\theta=1/(n+1)$，则
$$
         \mathbf E[(r_k^{\rm cur}\Theta')^\theta
                                \mid\text{过去}]\le \Theta^\theta . \tag{3}
$$
确实，新图的两份容量平均后是 Schur 补再去掉端点间边。树和为一个阶数至多 $n+1$ 的非负定矩阵行列式；其 $\theta$ 次幂凹。可由 $l$ 阶正定矩阵的 $\det(H)^{1/l}=\inf_{\det A=1,\,A>0}\operatorname{tr}(AH)/l$ 后再取小于等于一的幂得到。乘上消元主元还原旧树和。

对每个未消去的 $i\ne k$，记 $q_i^{\rm cur}$ 为当前物理图磁化，$r_i^{\rm cur}$ 为当前度数，撇号表示下一步。由单站变角，
$$
 \begin{split}
          q_i'-q_i^{\rm cur}&=d\,\Gamma_{ik}^{\rm cur},\\
          \mathbf E[r_i'\mid\text{过去}]
              &=r_i^{\rm cur}-(\Gamma_{ik}^{\rm cur})^2/r_k^{\rm cur}.
 \end{split}                                                        \tag{4}
$$
第二式包含连向两个端点的容量，故求和正好。第一式为鞅差，条件二次矩等于第二式减少的量。在消去站 $k$ 时记
$$
      t_k=q_k^{\rm cur}-q_k+1/d .
$$
最后一站不再随机移角，取 $t_k=q_k^{\rm cur}-q_k$。正交求和给
$$
                        \mathbf E\, t_i^2\le r_i^0 .                \tag{5}
$$
最后一站以前均为等号。

## 消元终值

置 $A=\prod_{i\in S}(t_i+q_i+i\sigma_i)$。以初始角和**原端点**在[实根插值 (3)](center.md#全部实根的权)读这份乘积的删根平方和，记为 $Y$。具体为
$$
  Y=\sum_K\frac{c_K^2}{M_G(u)^2}
       \prod_{i\in K\cap S}[(t_i+q_i)^2+1]\,
       \left(E_D e^{i\sigma(u)}
             \prod_{i\in S\setminus K}(t_i+q_i+i\sigma_i)\right)^2 .
$$
每步所乘单因子在当时图的复期望是 $1/d$，除以此期望后恰把场移到新角。末步因子期望是零，两个端点磁分子相乘为末站 $k$ 的 $\Gamma_{ak}^{\rm cur}\Gamma_{bk}^{\rm cur}$。因此 $\rho^2 Y$ 等于历次消元度数之积乘最后的辅助图树和，(3) 给
$$
                   \mathbf E[(\rho^2 Y)^\theta]\le \Theta_0^\theta .
                                                                    \tag{6}
$$
特别地，(5)、(6) 对同一份随机平移表成立，与挑选的删根记录无关。

## 余图的实根下盖

在一份属于 $\mathcal G_S$ 的记录上，若 $\sum_i t_i^2/X_i\le\eta_0$，$\eta_0$ 为小绝对常数，则它在 $Y$ 内的费用至少为
$$
             C^{-n}\, c_K^2 M_D(u)^2 M_G(u)^{-2}\prod_{i\in S} X_i .
                                                                    \tag{7}
$$
对被命中的站只需用 $(t_i+q_i)^2+1\ge(1-\sqrt{\eta_0})^2 X_i$。对余下的站集 $T=S\setminus K$，由删图序有 $\Delta_i=\sqrt{X_i}>0$。在余图初始角的归一复期望下考虑首一多项式
$$
        P(z)=\left\langle
            \prod_{i\in T}\left(z+
               \frac{t_i+q_i^D+i\sigma_i}{\Delta_i}\right)
                                           \right\rangle_D .
$$
实根性同[插值稿 (2)](center.md#全部实根的权)，余图不连通可逐个分量处理。其全部根 $\lambda_l$ 满足
$$
           \sum_l\lambda_l^2=
        \sum_{i\in T}\frac{t_i^2}{\Delta_i^2}
       +\sum_{i\ne j\in T}\frac{\Gamma^D_{ij}}{\Delta_i\Delta_j}
        \le \eta_0+\eta .
$$
第一等式比较前两项系数，末步用算术几何平均及 $0\le\Gamma^D_{ij}\le\Gamma_{ij}$。故取 $\eta_0+\eta\le1/4$ 有 $|P(1)|\ge2^{-|T|}$，乘回各 $\Delta_i$ 即得 (7)。

固定初始图与 $S$。记录有限，对所有 $\mathcal G_S$ 中的记录可取共同足够小的 $\rho$ 使 $\sum r_i^0/X_i\le2\eta$。由 (5) 和 Markov，(7) 的平移条件对每份都有至少 $3/4$ 的概率成立，取 $2\eta\le\eta_0/4$ 即可。按 (7) 右边的确定性权加总，至少以 $1/2$ 的概率保留总权一半。代入 (6)，得 (2) 右边暂用 $C^n\Theta_0/\rho^2$，因为 $2^{1/\theta}=2^{n+1}$。送 $\rho\downarrow0$ 如[树和稿 (3)](tree.md#一枚站的消去)即得 (2)。

## 抽样去筛选

给定 $K$ 且 $X>0$，独立抽取 $n$ 站，概率 $\mu_i X_i/X$。有 $\mu_i X_i\le\mu_i\Gamma_{ii}\le L$。因此抽中重复站的概率至多 $n^2 L/X$。另一方面
$$
   \mathbf E_{\rm 抽}
        \sum_{\ell\ne j}\frac{\Gamma_{i_\ell i_j}}{X_{i_\ell}}
        \le \frac{n(n-1)}{X^2}
                        \sum_{i,k}\mu_i\mu_k X_k\Gamma_{ik}
        \le n^2 L/X .
$$
所以若 $X\ge C_1 n^2 L$，以至少一半概率得到不同站且满足 $\mathcal G_S$。乘回 $X^n$，按每个不同的有序表用 (2)，再逐叶求和如[真命中 (5)](tree.md#加权求和)，得
$$
      E_*[X^n\mathbf1_{\{X\ge C_1n^2 L\}}]
                           \le C_2^n n^n B L^{n-1}.               \tag{8}
$$
尤其 (8) 的右边仅有一份阶乘，损失来自截断位置。截断以下用 $E_*X\le B$，来自[前两矩 (3)](../covariance/incidence.md#删根与虚三阶导数)，得到 (1) 的矩。更直接地，对足够大 $s$ 取 $n=\lfloor\sqrt{s/C_1}\rfloor$，得到
$$
    E_*[X\mathbf1_{\{X\ge sL\}}]\le C_2^n n^n s^{1-n} B
                  \le C B\exp[-c_0\sqrt s\log(2+s)].                \tag{9}
$$
这也给 (1) 的指数式并允许在指数内另乘 $\log(2+X/L)$，调小系数即可。因此若需极小尾量，混合一次式的 $\log^4(2/\epsilon)$ 可用 $C[\log(2/\epsilon)/\log(2+\log(2/\epsilon))]^2$ 代替。
