# 同一份高斯报告对全部外部读数的相对展开

ising-06 内部 selection，Lacia，2026-12-12 UTC。原格条件证明。采用[真实报告](report.md)、[生成元](generator.md)、[树界](cluster.md)、t16x [外壁相对投影][order]及 10 端[内外相对乘法 (2)][product]。本页控制同一随机事件上所有可用的外部环境和外部递增函数。线性项由同一组高斯数生成，扣掉它以后，余项同时获得小精度和大间距两个因子。

## 实验与结论

$Q_R$ 取最大范数格盒，$I=Q_R$。原格零场无限自由态为基准，$G$ 为二点，$g_r^2=G(0,\lfloor r\rfloor e_1)$。对 $I$ 加独立标准高斯报告 $W_j=\sqrt{t_j}\sigma_j+N_j$，$t_j\ge0$，后验场 $h_j=\sqrt{t_j}W_j$。取

$$
   \epsilon=\max_{i\in I}\sum_{j\in I}t_j g_{ij}^2,\qquad
      g_{ij}=g_{1\vee|i-j|}.
$$

用[生成元稿的路径](generator.md)从时间零读到一。以 $\xi_j$ 记**原格零场先验**下的创新终值，它们相互独立且为标准正态。终点场 $h$ 与 $\xi$ 一般不独立。下文 $L^p$ 取此基准真实实验。

外环境 $v$ 可以改变 $Q_T$ 边界及外部的实场、钉值和铁磁图，保留内部完整临界格和零场，$T/R$ 大于充分大的模型常数。$F$ 为只读该边界及外部的递增函数。对 $i\in I$ 写

$$
     u_i^v(h)=\operatorname{Cov}_{v,h}(\sigma_i,F),\qquad
     r_i^v(h)=u_i^v(h)/u_i^v(0),\qquad
     B_i(h)=b_i(h)=\partial_i c(h).
$$

$c$ 是原格远端磁荷。只对 $u_i^v(0)>0$ 取比，零时加报告后仍为零。设 $q=(R/T)^\gamma$，$\gamma>0$ 是固定模型常数。令

$$
       Z_i^v=\sum_{j\in I}\sqrt{t_j}\,\xi_j
             \frac{\kappa_{v,0}(\sigma_i,\sigma_j,F)}{u_i^v(0)} .
$$

那么每个固定 $p\ge2$、充分小的 $\epsilon$ 满足

$$
 \boxed{\begin{aligned}
       \|\log B_i(h)\|_p&\le C_p\epsilon,\\
       \left\|\sup_{v,F}|Z_i^v|\right\|_p&\le C_p q\sqrt\epsilon,\\
       \left\|\sup_{v,F}
          |\log r_i^v(h)-\log B_i(h)-Z_i^v|\right\|_p
                                          &\le C_p q\epsilon .
 \end{aligned}}                                                     \tag{1}
$$

若有 $\omega>0$ 及 $C_0<\infty$ 使

$$
    \max_{i\in I}\sum_{j\in I\cap Q_s(i)}t_j g_{ij}^2
                       \le C_0\epsilon (s/R)^\omega
                                     \qquad(1\le s\le R),          \tag{2}
$$

则 (1) 三项均可在取 $p$ 阶范数**以前再对 $i\in I$ 取最大值**。上确界可用外壁图样的有限维数据表示，或直接用下文给出的可测共同上盖。即使按本次报告事后选取 $v,F$，也可用 (1) 的绝对值界。固定选择时 $Z_i^v$ 均值为零，事后选择时不能照用均值为零。

## 固定外端的精度展开

先在含完整零场 $Q_{8R}$ 的任一固定先验下作本身的真实报告，有一枚外端 $F$，归一以各自的初值。沿用 $r_i$ 及 $Z_i$，本节的 $Z_i$ 用这份先验自己的创新终值。则

$$
     \|Z_i\|_p\le C_p\sqrt\epsilon,\qquad
     \|r_i-1-Z_i\|_p\le C_p\epsilon .                               \tag{3}
$$

这是[生成元 (8)](generator.md)取总权一。初始值互相可比，由[相对稿 (2)](relative.md)。原格远端版本有 $r_i=B_i$，因零场翻号 $Z_i=0$。由[报告稿 (2)](report.md)的逆矩界和 $|\log x|\le |x-1|(1+x^{-1})$ 得 (1) 第一式。

现在证明 (2) 下的同时版本。记初值处

$$
     D_{ij}=\frac{\kappa(\sigma_i,\sigma_j,F)}{u_i},\qquad
     D_{ijk}=\frac{\kappa(\sigma_i,\sigma_j,\sigma_k,F)}{u_i},
              \qquad u_i=\operatorname{Cov}(\sigma_i,F) .
$$

由[生成元 (2)、(8)](generator.md)多取一阶，$\xi$ 暂用本身的创新值，得

$$
 r_i=1+Z_i+Y_i+E_i,\qquad \|E_i\|_p\le C_p\epsilon^{3/2},
$$

$$
    Y_i=-\sum_j t_j C_{ij}u_j/u_i+
                 \tfrac12\sum_{j,k}\sqrt{t_jt_k}\,D_{ijk}
                                              (\xi_j\xi_k-\delta_{jk}).
                                                                        \tag{4}
$$

这里 $C_{ij}$ 是该先验协方差。将 $F$ 远移即有 $B_i$ 的版本。

记录系数所需的位置差。如果 $i,i'$ 的间距为 $l$，其它标号都离 $i$ 至少 $s$，$l\ll s\le R$，则对 $A$ 为一或两枚其它标号有

$$
  |D_{iA}-D_{i'A}|
      \le C(l/s)^\beta H(iA),\qquad
  |C_{ij}-C_{i'j}|\le C(l/s)^\beta g_{ij}^2.                         \tag{5}
$$

$H$ 是[树界](cluster.md)中的树权。第一项对单枚其它标号即[相对稿 (8)](relative.md)，分母的位置变化由该稿 (2) 支付。两枚时也可直接使用树界的分块证明，在第一槽置 $\sigma_i-\sigma_{i'}$。具体地，按原来的 $i$ 位置选盒。含该槽的块若还有其它标号，块的直径至少为 $s$，故其归纳分块时的子盒半宽至少为 $c s$。首次使该槽单独成块时，仍有这一半宽，$i,i'$ 都在盒的深处。该块在两张有序壁下的预测差由[零场小盒比较 (7)](relative.md)上盖于 $C(l/s)^\beta$ 乘 $\sigma_i$ 的预测差，振幅也多同一因子。按树界 (5)–(9) 回代，每一项恰有一个块含这枚槽，故该因子保留。这里只需至多三个标号，$l/s$ 可预取充分小。若该块内的子分割只在部分标号上取条件累积量，含此槽而又含别的标号时直径仍至少 $s$，因此同一归纳适用。第二项同理，或在 $i$ 周围的小盒用有序比较配以 $\sigma_j$。$u_i$ 的位置差仍由相对稿处理。

取 $\alpha=l/R$ 充分小，$s$ 在 $\sqrt\alpha R$ 附近取整。对 $Z_i,Y_i$，在所有其它标号距 $i$ 至少 $s$ 的部分用 (5)，其余部分用 (2)。具体地，$\sum_{j,k}t_jt_k H(ijk)^2\le C\epsilon^2$，若要求 $j$ 在 $Q_{2s}(i)$ 里，先按[生成元 (3)](generator.md)删掉 $k$，再用 (2) 删 $j$，上盖变成 $C\epsilon^2(s/R)^\omega$。$i'$ 同样可取 $3s$，$j,k$ 交换亦同。一阶系数及确定漂移只用一遍求和。中心高斯二次型的 $p$ 阶范数至多为系数矩阵二范数乘 $C_p$，可将实对称矩阵对角化，再按偶整数阶矩展开，每个有贡献的独立中心变量至少出现两次。故有 $\delta>0$ 满足

$$
  \|Z_i-Z_{i'}\|_p\le C_p\sqrt\epsilon\,\alpha^\delta,\qquad
  \|Y_i-Y_{i'}\|_p\le C_p\epsilon\,\alpha^\delta .
$$

大 $\alpha$ 用单点界。按[报告稿末节](report.md#同时控制所有点)的二幂网链，先取充分高的有限矩，即得某个 $\zeta>0$ 下 $Z,Y$ 的 $C^\zeta(I/R)$ 范数分别有 $O_{L^p}(\sqrt\epsilon),O_{L^p}(\epsilon)$ 上盖。由该稿 (4) 对 $r$ 的上盖，可减小 $\zeta$ 使 $E$ 的该范数为 $O_{L^p}(1)$。取网宽 $\epsilon^{2/\zeta}$，每个非空网盒保留一枚代表，至多 $C\epsilon^{-6/\zeta}$ 枚。在代表上用 (4) 及充分高矩阶控制最大值，在网盒内补 $C^\zeta$ 误差，得 $\|\max_i |E_i|\|_p\le C_p\epsilon$。由此得到 (3) 的同时版，再用报告稿 (4) 的最小值逆矩，得 (1) 第一式同时版。

## 同一报告下的有序壁差

回到基准真实实验，记 $S=\partial Q_{L R}$，$L\ge16$ 固定充分大，原格无场壁律为 $\pi$。用 $a$ 表一张壁图样，$m_i^a(h)$ 为给定该壁后的单站均值，$m_i^*(h)$ 为基准先验的后验均值，$l_a(h)$ 为给定壁时报告密度与基准报告密度之比。$l_a(h)$ 就是 $W_h=\exp(h\cdot\sigma)/E_0\exp(h\cdot\sigma)$ 给定壁的条件期望。由[两区相对混合][mix]，$c\le l_a(h)\le C$ 对一切图样和实场同时成立。

对可微函数 $U(h)$ 用下列记号，求导均在 $h=0$ 处，使用基准创新终值。

$$
      \dot U=\sum_j\sqrt{t_j}\xi_j\,\partial_j U(0),\qquad
                   R(U)=U(h)-U(0)-\dot U .
$$

下文所写的 $O_p$ 均为 $L^p$ 范数上盖，可对任意预定有限矩阶使用。有 (2) 时带 $i$ 的上盖均先取所有 $i$ 的最大值。对任意两张壁 $a,b$，记 $D_i^{ab}=m_i^a-m_i^b$，声称

$$
 \begin{aligned}
    l_a-1&=O_p(\sqrt\epsilon),\qquad R(l_a)=O_p(\epsilon),\\
    D_i^{ab}(h)-D_i^{ab}(0)&=O_p(g_R\sqrt\epsilon),\qquad
                               R(D_i^{ab})=O_p(g_R\epsilon).
 \end{aligned}                                                       \tag{6}
$$

先证 $l_a-1$。按路径时刻 $s$ 的定义，$l_a$ 是基准实验的密度鞅，商法则给

$$
        dl_a=l_a\sum_j\sqrt{t_j}(m_j^a-m_j^*)\,dI_j .
$$

共同实场下 $|m_j^a-m_j^*|\le Cg_R$，且 $g_R^2\sum t_j\le C\epsilon$，故鞅矩界即证，所有时刻一致。

若 $a\ge b$，把两张壁不同的所有站用同一枚外部开关自旋 $O$ 替代，不变的站保留对应钉值。选 $O$ 上的实场使 $O=\pm1$ 先验概率各一半。此图是允许的铁磁宿主，给定开关后恢复两种内区律。给报告后令 $\lambda=\Pr(O=+1\mid W)=l_a/(l_a+l_b)$。二值公式给出

$$
        D_i^{ab}(h)
             = D_i^{ab}(0)\,
                      \frac{r_i^{O}(h)}{4\lambda(1-\lambda)} .
$$

零初值时两个响应均为零。$|D_i^{ab}(0)|\le C g_R$，而

$$
      [4\lambda(1-\lambda)]^{-1}-1
                      =(l_a-l_b)^2/(4l_a l_b)=O_p(\epsilon)
$$

在零处一阶导也为零。对开关的 $r_i^O$ 用 (3)，其报告路径律相对基准的密度为 $(l_a+l_b)/2$，上下有常数界，故矩界可直接传回。其自身的创新终值和基准的第 $j$ 项相差至多 $C\sqrt{t_j}g_R$，因为在路径的每个时刻两份均值都在同一对全正、全负壁的均值间。由[相对稿 (4)](relative.md)及初值可比，替换该创新的线性项误差至多 $C\sum_j t_j g_{ij}g_R\le C\epsilon$，逐点且一致。这样证明 (6) 第二行。无序两壁先各与 $a\vee b$ 比较即可。

现在用 $m_i^*=\sum_b\pi(b)l_b m_i^b$，得

$$
     m_i^a-m_i^*=\sum_b\pi(b)l_b D_i^{ab}.
$$

由刚证结果与 Minkowski，这个差在时刻 $s$ 相比初值变化 $O_p(g_R\sqrt\epsilon)$，所有 $s$ 一致。代回 $l_a$ 的鞅方程，扣去初始系数的随机积分，得 $R(l_a)=O_p(\epsilon)$。该积分正是 $\dot l_a$。至此 (6) 全部证明。这里未在 $p$ 阶范数内部对壁取最大值。

## 积去壁图样

以 $a$ 为函数变量，定义

$$
     L=l_a,\qquad
     H_i=l_a(m_i^a-m_i^*)=
                    l_a\sum_b\pi(b)l_b D_i^{ab}.
$$

$\pi L=1,\ \pi H_i=0$，$\ell(H_i)=B_i(h)$，末式由壁内外条件独立和磁荷定义。$L(0)=1$，$H_i(0)$ 是无场壁预测。用 $\|\cdot\|_1$ 记 $\pi$ 上一次范数，设

$$
 \begin{aligned}
  A_i&=\|L-1\|_1+g_R^{-1}\|H_i-H_i(0)\|_1,\\
  D_i&=\|R(L)\|_1+g_R^{-1}\|R(H_i)\|_1 .
 \end{aligned}
$$

由 (6) 与乘积公式，两个一次差的乘积付 $O_p(\epsilon)$。先按 $\pi$ 积分，Minkowski 给出

$$
              \|A_i\|_p\le C_p\sqrt\epsilon,\qquad
              \|D_i\|_p\le C_p\epsilon .                           \tag{7}
$$

(2) 下保持先对 $i$ 取最大值。实际值还有确定上盖 $A_i\le C$，由共同实场比较给 $|D_i^{ab}|\le Cg_R$ 和 $L\le C$。

固定任一外端，写 $\nu=E_{v,0}$、$U=\operatorname{Cov}_{v,0}(\sigma_0,F)$，取 $T/R$ 充分大。对壁函数 $P$，相对混合与[有序投影][order]给出

$$
   |\nu P-\pi P|\le Cq\|P\|_1,\qquad
   |\operatorname{Cov}_{v,0}(P,F)/U-\ell(P)|
                                  \le C q g_R^{-1}\|P\|_1 .       \tag{8}
$$

$|\ell(P)|\le C g_R^{-1}\|P\|_1$。若 $U=0$，(8) 乘回后其协方差全部为零，因而不用取比。令 $V(P)=\operatorname{Cov}_{v,0}(P,F)/U$，$d=V(H_i(0))=1+O(q)$，$z=\nu L=1+O(q A_i)$。则

$$
   r_i^v=\frac{V(H_i)}{dz}
                    -\frac{\nu H_i\, V(L-1)}{dz^2}.
$$

设 $J=H_i-H_i(0)$，$K=L-1$。右侧减 $B_i=1+\ell(J)$ 后，在 $(J,K)=(0,0)$ 的线性项为

$$
       \mathcal L_i^v(J,K)
          =V(J)/d-\ell(J)-\nu K-\nu H_i(0)V(K)/d .                 \tag{9}
$$

对 $\pi J=\pi K=0$，由 (8) 有 $|\mathcal L_i^v(J,K)|\le C q (g_R^{-1}\|J\|_1+\|K\|_1)$。实际余项至多 $Cq A_i^2$，因为 $|\nu J|\le C q g_R A_i$、$|\nu K|\le C q A_i$、$|V(K)|\le C A_i/g_R$ 且 $z$ 有固定正下盖。$B_i$ 在零处一阶导消失，故 $\mathcal L_i^v(\dot H_i,\dot L)=Z_i^v$。得到同时的

$$
      |r_i^v-B_i|\le C q A_i,\quad
      |Z_i^v|\le C q(A_i+D_i),\quad
      |r_i^v-B_i-Z_i^v|\le C q(D_i+A_i^2).                          \tag{10}
$$

最后[内外相对乘法 (2)][product]给 $r_i^v/B_i=1+O(q)$，对任意实报告均成立。基准磁荷 $B_i>0$ 可由[报告稿的正 Laplace 表示](report.md#正-laplace-表示与对数半凸性)在远端极限后得到，或仅取其逆矩给出的满测度事件。由 $\min(r_i^v,B_i)\ge cB_i$，有

$$
   |\log r_i^v-\log B_i-(r_i^v-B_i)|
       \le C q A_i\,(|1-B_i|+q A_i)/B_i .
$$

用 (3)、(7) 和逆矩即得 (1)。

## 范围与版本

若由任一预先固定的外环境真实生成报告，则其 $I$ 边际与基准密度比上下有共同常数界，故 (1) 的绝对矩上盖照旧，线性项仍用基准创新，未声称此时它仍是中心高斯。外部记录必须和报告区之间保留完整无场盒。不能把 (1) 直接用于已观测到相邻站的逐点扫描。未由此证明 Comparator C。

[报告稿](report.md)、[生成元](generator.md)、[树界](cluster.md)、[相对稿](relative.md)、外壁相对投影和 10 端相对乘法的 Git blob 前缀依次为 `552e831daba9`、`059a64f518ea`、`818bbf32281b`、`1886acff82b5`、`19c6e49d1e86`、`3a04d83aa542`。写作时 atlas 缓存 HEAD 为 `588fa9ccd570b7bea92f36153e9b02eae2a3ad08`。

[order]: ../../20261211-ising-kac-fold/extremal/order.md
[mix]: ../../20261211-tangent-uniqueness/fk/mixing.md
[product]: ../../20261211-ising-c4-10-replica-coupling/hinge/product.md
