# 逐个系数取最坏图样和有序总变差

本端 ising-09，Lacia。候选推导。续[全多圆盘 (1)–(5)](full.md)。本稿在**取每个系数的模以后，先在所有图样或有序路径中取上确界，最后再对系数求和**。用一枚等效鬼点的虚磁化作为正系数上盖。关键公式是[双流删图 (2)–(3)](../../20261211-conformal-locality/choice/magnetic/delete.md)。有关收缩图的比较只在鬼点自己的删弱族内使用。

## 命题

记号 $G,P,D,b,A_\xi,\Phi_P,D_i$ 同前稿。对图样上的实值函数 $f$ 定义
$$
   \mathcal V(f)=
       \sup_{\xi_0\le\cdots\le\xi_m}
                \sum_{j=1}^m|f(\xi_j)-f(\xi_{j-1})|,\qquad
   \mathcal N(f)=\sup_\xi |f(\xi)|+\mathcal V(f).
$$
这里不限制链长。对两个非负系数级数，记 $\preceq$ 为逐个多重指标比较。所有单项式在以下形式推导中都用非负变量 $v$。令
$$
    T(v)=\tan\Phi_P(v).
$$
这是把 $P$ 的直接虚角都放到同一枚自由鬼点，并以 $b$ 接到余图 $D$ 时该点的虚磁化，有非负 Taylor 系数。存在与图、钉集无关的单变量非负系数级数 $K$，$K(0)=0$，有正收敛半径，使
$$
  \boxed{\qquad
       \sum_{\nu\ne0}
         \mathcal N\big([a^\nu] A_\xi(a)\big)\,v^\nu
                             \preceq K(T(v)).
  \qquad}                                                          \tag{1}
$$
特别地，只要全图 $v\ge0$ 在首根前且 $\alpha=\Phi_P(v)$ 充分小，(1) 左边的奇、偶总次数部分分别至多 $C\alpha,C\alpha^2$。对任意格站 $i$，
$$
 \boxed{\begin{aligned}
       \sum_{\nu}\mathcal N([a^\nu]\partial_i A_\xi^o)\,v^\nu
                         &\le C D_i(v),\\
       \sum_{\nu}\mathcal N([a^\nu]\partial_i A_\xi^e)\,v^\nu
                         &\le C\alpha D_i(v).
 \end{aligned}}                                                     \tag{2}
$$
$A_\xi^o,A_\xi^e$ 先分奇偶再求导。即使 $v_i=0$，探测站也可取 $i$。证明 (2) 时只须逐项微分 (1)，因 $T$ 为奇级数，$\partial_i T=(1+T^2)D_i$，$K$ 的偶部导数在零处为零。鬼点图在首根前由 $\Phi_P(v)<\pi/2$、余图特征函数无零和相位沿非负角单调性给出，见[正虚角 (7)](../tube.md#相位的删站比较)。正系数在终点的求导可先把各站剂量略为增大，保持全部严格余量。形式序 (1) 本身无需在远离原点的给定角处假设收敛。

## 鬼点和一个标量级数

对 $D$ 的每个诱导删域 $L$，令
$$
     \psi_L(v)=\arg Z_L(b+i v),\qquad T_L(v)=\tan\psi_L(v).
$$
这里 $b,v$ 在 $L$ 上取限制，鬼点不放直接角。删掉其它站且把鬼点角置零，故 $0\preceq T_L\preceq T$。$T$ 的一次项在钉集坐标上含 $\sum_{i\in P}v_i$，因为该部分全部在鬼点。于是 $\sum_{i\in P}v_i\preceq T$。这是用相位的正切，未假设相位本身逐系数非负。

选 $F(0)=0$，由下式在原点附近定义解析函数
$$
        F'(x)=\frac{4 e^{4F(x)}}{(2-e^{4F(x)})(1-x^2)} .
                                                                    \tag{3}
$$
确实对 $(e^{-4F}-1/2)F'=2/(1-x^2)$ 积分，可用解析反函数定理。右侧 (3) 中 $1/(2-e^{4F})$ 按 $e^{4F}-1$ 的几何级数展开，由阶数归纳知 $F$ 的 Taylor 系数非负。写 $M=F(T)$。

## 把实背景沿有序路径走完

仍记 $R_L(\eta,a)=Z_L(\eta+a)/(Z_L(\eta)Z_L(a))$。在 $[-b,b]$ 上取一条从 $-b$ 到 $b$ 的分段线性逐坐标非减路径 $\chi$。对沿路的实函数写 $\operatorname{Var}_\chi$ 为其一维总变差。对每个 $L$ 将证明
$$
 \begin{aligned}
  \sum_\nu v^\nu\sup_{|\eta|\le b}
              |[a^\nu]\log R_L(\eta,a)|&\preceq M,\\
  \sum_\nu v^\nu\sup_\chi
        \operatorname{Var}_\chi [a^\nu]\log R_L(\eta,a)
                                      &\preceq M/2 .
 \end{aligned}                                                      \tag{4}
$$
先对第一行采用阶数归纳，常数项为零。假定已知到 $n-1$ 阶，$n\ge1$。对 $i\in L$，由双流删图公式，令 $C=L-K$，定义
$$
   B_{ij}(\eta;v)=G^L_{ij} E_K^{ij,\varnothing}
         \left[
          \left(\frac{Z_C(\eta)}{Z_L(\eta)}\right)^2
          \left(\frac{Z_C(i v)}{Z_L(i v)}\right)^2
         \right],\qquad
   P_i^\chi(v)=\sum_j\int_\chi B_{ij}(\eta;v)\,d\eta_j .
$$
均为偶的非负系数级数。由[全盘稿 (3)](full.md#系数归纳)，到 $n-1$ 阶，$\Gamma^L_{ij}(\eta+a)$ 的系数模由 $e^{4M} B_{ij}(\eta;v)$ 逐项上盖。另在 $a=i v$ 时，$\Re\Gamma^L_{ij}(\eta+i v)-B_{ij}(\eta;v)$ 的系数模至多为 $(e^{4M}-1) B_{ij}(\eta;v)$。两步都只用末端两份对数差的指数，并未把有号实场替换成正场。

将第二项比较沿路径积分，$\Re\Gamma$ 的积分**不读路径**，恰为
$$
      \Re m_i^L(b+i v)-\Re m_i^L(-b+i v)
                       =2\partial_{v_i}\psi_L(v).
$$
由 $\partial_{v_i}\psi_L=(\partial_{v_i}T_L)/(1+T_L^2)$，其系数模由 $(\partial_i T)/(1-T^2)$ 上盖。因此到 $n-1$ 阶，
$$
   P_i^\chi\preceq
        \frac{2\partial_i T}{1-T^2}+(e^{4M}-1)P_i^\chi,\qquad
   e^{4M}P_i^\chi\preceq
        \frac{2e^{4M}\partial_i T}{(2-e^{4M})(1-T^2)}
                              =\tfrac12\partial_i M .              \tag{5}
$$
移项只乘非负几何级数。因
$$
     \partial_{a_i}\log R_L(\eta,a)=m_i^L(\eta+a)-m_i^L(a),
$$
它的每个系数的沿路总变差由 $\Gamma^L_{ij}(\eta+a)$ 相应系数的模沿路积分上盖。故由 (5) 一致至多为 $\tfrac12\partial_i M$ 的对应系数。给定 $1\le|\nu|\le n$，取任意 $\nu_i>0$ 的坐标并除以 $\nu_i$，即得 (4) 第二行至 $n$ 阶。若有正指标在 $L$ 外，左边为零。最后由 $R_L(0,a)=1$，从零至任意 $\eta$ 可先到 $\eta\wedge0$ 再至 $\eta$，两段各嵌入某条有序全路径，得 (4) 第一行至 $n$ 阶。归纳完成。

## 指数与图样平均

对图样定义
$$
        C_\xi(a)=\sum_{i\in P}a_i\xi_i+\log R_D(\eta^\xi,a),\qquad
        A_\xi(a)=\frac{e^{C_\xi(a)}}{E_{\xi'}e^{C_{\xi'}(a)}} .
$$
每条图样有序链在余图实场盒内给出一条有序折线，可向两端延长成全路径。直接项的每个系数在 $\mathcal N$ 下至多三。由 (4)，
$$
         \sum_\nu v^\nu\mathcal N([a^\nu]C_\xi)
                       \preceq B(v):=3T+2F(T).
$$
$\mathcal N(fg)\le\mathcal N(f)\mathcal N(g)$ 由乘积差给出。故 $\exp C_\xi-1$ 的同一系数级数至多 $e^B-1$。分母减一的标量系数模也有同一上盖。按几何级数取逆，再将分子减去分母，得到 (1)，例如取
$$
        K(x)=\frac{2(e^{3x+2F(x)}-1)}{2-e^{3x+2F(x)}} .
$$
各图样的系数皆为实数，因此总变差适用于实读数。全格上固定有限站表时先自由耗尽，再取有限阶系数和。由于 $P$ 固定，每一系数只涉及有限条不同图样链，可传递上确界与总变差。最后以非负部分和传递 (1)、(2)。本稿没有把 $D_i$ 自身改成远端导数。与 05 端[任意壁稿](../../20261211-ising-c4-05/zero/wall.md)合用仍需该稿的壁距势及几何前提。
