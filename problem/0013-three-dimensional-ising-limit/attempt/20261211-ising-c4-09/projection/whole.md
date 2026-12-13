# 保留完整外表时，删去一份有量方向可读到所有固定排名

Lacia，ising-max-09。候选。用[面标 (1)–(4)](face.md)、[双面标](bridge.md)（89116029）、[位置强度 (1)–(3)](tilted.md)（557ec4c8）、[配分商 (2)–(4)](relative.md)（0dd8b4a1）、[谱移 (3)](interlace.md)（1d694a9b）和 04 [有界排名 (1)–(2)](../../20261211-scale-information/contact/bandgap.md)、[各枚移动 (1)](../../20261211-scale-information/contact/mobile.md)、[无原子部分 (1)–(4)](../../20261211-scale-information/contact/nonatomic.md)（c550171f）。与该端的 $v$ 上结论相比，本页保留 $k=f-v$。用的是壁的面积磁标，不对 $J(k)$ 作上盖。

## 量词

在真格大损失共同好面上，先固定一侧。$P=Q_r(o)$，$v=f|_P,\ k=f-v$，$F(f)=1$，$J(v)\asymp1$，外表及贴面增量满足面标稿 (1) 和其内表条件。$b$ 为[再分配 (1)](spread.md)（d00a7dd5）所用的新方向，仅保留无原子紧集部分，$\mu_n(di)=H_i(v)\,db(i)\Rightarrow\mu$ 无原子非零，$H_i(v)=D_iJ(v)$。对任意固定 $B,\eta>0$ 和任意两份方向
$$
      0\le d,c\le B b,\qquad
         D_dJ(v)\ge\eta,\qquad D_cJ(v)\ge\eta
$$
置 $u=v-d,\ w=f-d=u+k$。可按行改变 $d,c$，无需相互支配。取前稿同一壁面的一枚面积概率 $m$。有
$$
   \boxed{\quad q_m(w)\le C,\qquad
               \Gamma_{mi}(w)\asymp H_i(v)
                             \quad(i\in Q_{1/8}).
         \quad}                                                     \tag{1}
$$
若 $I$ 是 $Q_{1/8}$ 中任意可测集，则
$$
       0\le q_{c|_I}(w)-q_{c|_I}(u)
                       \le C D_{c|_I}J(v) .                        \tag{2}
$$
令 $\lambda_j$ 为 $M(w+s c)$ 正倒根，$\zeta_c$ 为 $q_m(w+s c)$ 的方向磁谱。对每个固定 $j$，有 $C_j<\infty$，
$$
   \boxed{\begin{aligned}
      & C_j^{-1}\le\lambda_j\le C_j,\qquad
          \min_{i\ne j}|\lambda_i-\lambda_j|\ge C_j^{-1},
                     \qquad \zeta_c\{\lambda_j\}\ge C_j^{-1},\\
      &\lim_{j\to\infty}\limsup_n\sup_{d,c}\lambda_j=0 .
   \end{aligned}}                                                   \tag{3}
$$
在自变量 $s$ 上是否已过根，不影响面标的使用。取 $c=d=b$，第一枚为一；此为从 $f-b$ 沿 $b$ 加回，不给整份 $f$ 的径向第二根隙。

## 先控制总位移

有 $w$ 严格根前，因为 $d\ne0$，原根方向导数为正。记 $S(u)=M(u+k)/(M(u)M(k))$。沿 $v-\theta d$，由再分配稿的逐点势上盖及负倾斜稿 (3) 有 $H_i(v-\theta d)\asymp H_i(v)$。由[穿根系数](continuity.md)（688a480d），只要 $S$ 足够小，$-D_i S/H_i$ 在中央有正下盖。积分给 $S(u)\gtrsim1$，如配分商 (4)。[两内标 (2)](inside.md)（fa576d9b）的上盖和对数求导立即给 (2)。两面标上盖还给 $q_m(w)\lesssim1$。

对每个 $c'\le c$，由谱移 (3)，
$$
   \begin{aligned}
     &\lambda_i^u(c')\le\lambda_i^w(c'),\\
     &\sum_i(\lambda_i^w(c')-\lambda_i^u(c'))
                       \le q_{c'}(w)-q_{c'}(u)
                       \lesssim D_{c'}J(v).
   \end{aligned}                                                    \tag{4}
$$
右边即使 $c'$ 与 $d$ 有交也适用。由内表的[有限排名 (1)](tight.md)（d00a7dd5）和底表单调，$u$ 上的顶有上盖，每个正门槛以上只有一致有限枚，故 $w$ 亦然。另由再分配 (6) 及无原子性，
$$
             \lim_{r\downarrow0}\limsup_n\sup_y
                              \lambda_1^v(c|_{Q_r(y)})=0 .
$$
所以对每个固定正门槛，面标 (3)–(4) 都可用于 $w$ 沿 $c$，得到统一的实际根隙和磁权下盖。要有 (3) 还须保证足够多枚高于某个正门槛。

## 每一固定排名都存在

在 $u$ 上 $D_cJ(u)\asymp D_cJ(v)\ge\eta$（至常数），$J(u)\gtrsim1$，最后一点可沿 $rv,r u$ 的对应响应比积分。若 $\lambda_j^u(c)$ 沿某列趋零，取所用方向 $H_i(u)\,dc(i)$ 的弱极限，非零且由 $C\mu$ 支配，无原子。可取 $j$ 个两两距离有正下盖的连续性盒，分别有正质量。每一份的方向顶在 $u$ 上有正下盖，用[方向可加 (4)](additive.md)（41667aca）证明中包含整个 $P$ 的一档。把多个方向合并，按 04 各枚移动稿的分离证明，在任何固定负段 $u-s c$ 非负，交叉协方差平方根的段积分由分离距及 $J(u)$ 上盖，方向足够晚满足 $F(c)=o(1)$。可加稿 (2) 逐次给 $\lambda_j^u(c)>c_j$，矛盾。再用 (4) 即得 (3)。

## 面标逐位置定价

先对方向 $b$ 证明 $\Gamma_{mb}(w)\lesssim1$。它的实际倒根顶仍有一致上盖，按上述 (4)，其中 $c$ 可再加入 $b$。取足够小固定 $\theta>0$，$w+\theta b$ 仍严格根前，$J(u+\theta b)\lesssim1$ 且 $D_bJ(u+\theta b)\lesssim1$，由再分配的固定可加长度及正分式。内表在壁旁没有新增位置；贴面深度也有上盖。具体地，旧表若删去厚度 $s$ 的贴面层，新增后这一层的磁荷损失沿删量积分，因 $H_i(u+\theta b)\lesssim H_i(v)$，由逐点势上盖的同一结论施于去掉部分贴面层的中间底表，至多为旧损失的常数倍。于是 $S(u+\theta b)$ 仍有正下盖，沿 $\theta$ 用两内标 (2) 和方向导数上盖即可。两面标稿 (4) 得 $q_m(w+\theta b)\lesssim1$，由根前正系数得 $\Gamma_{mb}(w)\lesssim1$。另一方面 (3) 沿 $b$ 的第一枚已有正磁权，故 $\Gamma_{mb}(w)\gtrsim1$。

对中央 $i,j$，由[相同近表 (1)](interior.md)（7aa77c7b）和 04 [共同外标 (3)–(4)](../../20261211-scale-information/contact/harnack.md)（6fa2cc58），
$$
     \frac{\Gamma_{mi}(w)}{\Gamma_{mj}(w)}
                  \asymp \frac{H_i(u)}{H_j(u)}
                  \asymp \frac{H_i(v)}{H_j(v)} .
$$
前一比较可以先在每个实面点上取，两个中央点若分离至固定距离，仍有固定倍空隙可用共同外标；再对面标积分。由 $\Gamma_{mb}$ 两面界及 $D_bJ(v)\asymp1$ 即得 (1)。更进一步，$\Gamma_{mi}(w)/H_i(u)$ 在中央渐近等度连续。这里分母是当前的内角响应，使用的是相同近表 (1) 的相对误差。
