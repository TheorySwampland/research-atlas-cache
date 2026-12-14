# 固定周期阶梯反复重抽的精确宏观速度

## 1　结论

采用[两核稿 (1)–(8)](stairkernel.md)、[多步稿 (1)–(6)](stepflow.md)、[真面热浴 (4)–(5)](kineticwall.md)、[07 普通时间稿][ordinary]及相应候选前提。以下均为原格纸面候选。$T$ 为题定 Ising 模型从整面到相邻面的实际转移。取有限多个有共同周期的图样 $S_j$，由[多步稿](stepflow.md)的条件重抽 $C_{S_j}$ 和 $T$ 以固定概率混合为
$$
   K=qT+\sum_j p_j C_{S_j},\qquad q+\sum_jp_j=1,\quad q,p_j\ge0.
$$
**每一步都用同一个核**，周期原点固定。各步的随机选择独立。假设在整面二次空间有型下界
$$
                  I-K\ge a(I-T),\qquad a>0 .                        \tag{1}
$$
$q>0$ 时自动成立。若 $q=0$ 而每个图样与补集等概率，也自动成立，$a$ 可与图样无关。上界 $I-K\le2(I-T)$ 总成立，因为 $C_S\ge T^2$。

**定理。** 存在只由微观核确定的 $v(K)\in[a,2]$，对任意 $0<t_0<t_1$、$B<\infty$，
$$
 \boxed{\quad
 \lim_{R\to\infty}\sup_{t_0\le t\le t_1}\sup_{|F|\le1}
   \big\| K^{\lfloor tR\rfloor} F
            -T^{\lfloor v(K)tR\rfloor} F\big\|_{L^2(\mu)}=0 ,
 \qquad F\text{ 只读半宽 }BR\text{ 的面片} .\quad}                  \tag{2}
$$
片心可任取。在同一半宽 $BR$ 的水平盒内，任意固定个相隔正宏观时间的有界面读数的联合矩也作相同换算，各时间段可用不同的固定核。未预取磁切线。可先在原格上测量速度，取有界的远端预测 $f_R$，最低高度 $cR$、水平半宽 $BR$，使 $\langle f_R,(I-T)f_R\rangle\gtrsim R^{-1}$，例如[位移稿 (10)、第 6 节](clockplane.md)的磁点替身。则
$$
 \boxed{\quad v(K)=
 \lim_{n\to\infty}\lim_{R\to\infty}
 \frac{\langle f_R,(I-K)K^n f_R\rangle}
      {\langle f_R,(I-T)f_R\rangle}
 \ \le\ q+2\sum_j p_j(1-h(S_j)) .\quad}                             \tag{3}
$$
两重极限中内极限的存在见第 6 节。也可用该节仅涉及固定次数和取下确界的算法。

特别对 $K=T+p(M_S-T)$，$M_S=(C_S+C_{S^c})/2$，
$$
    c\le v(K)\le 1-pd(S),\qquad
    v(K)=1-pd(S)+O(p^2 d(S)) \quad(p\downarrow0),                    \tag{4}
$$
$d(S)=h(S)+h(S^c)-1$ 至少是常数乘台阶边密度。任一非平坦周期的互补重抽均实现严格的宏观减速，包括 $p=1$。这里没有把各步的单次读数直接相加。单向重抽可有严格非线性，见[多步稿末节](stepflow.md)。

## 2　先允许一步转移由两步的多项式给出

记 $B_0=I-T^2$，$A=I-K$。先将 $T$ 那一项代以 $Q(T^2)$，其中 $Q$ 为实多项式，$Q(1)=1$，$0\le Q(y)\le1$ 于 $[0,1]$，且 $(1-Q(y))/(1-y)$ 在该区间有正下盖。仍称该算子为 $K$，要求 (1)，允许把上界常数 $2$ 换为某个 $b$。此步只用 $0\le K\le I$ 的自伴谱及
$$
                       a B_0/2\le A\le b B_0 .
$$
不要求多项式核保正函数。$q=0$ 的情形无需近似。

把[两核稿 (1)](stairkernel.md)用于各 $S_j$ 和 $\varnothing$，后者有 $C_\varnothing=T^2$。令 $P(y)=(1-Q(y))/(1-y)$。有有界的梯度算子 $N$ 及通量 $\mathcal J$ 使
$$
 DK=N D,\qquad
 \langle g,A u\rangle=\langle Dg,\mathcal J Du\rangle,\qquad
 \|\mathcal J Du\|^2\le C\langle u,A u\rangle .                      \tag{5}
$$
确切地
$$
 N=qQ(N_\varnothing)+\sum p_jN_{S_j},\qquad
 \mathcal J=q J_\varnothing P(N_\varnothing)+\sum p_jJ_{S_j}.
$$
每个非负有界 $J_S$ 给
$\|J_S Du\|^2\le C\langle u,(I-C_S)u\rangle\le C\langle u,B_0u\rangle$。多项式项取 $P(T^2)u$ 代 $u$，谱上盖即可。$\mathcal J$ 无需自伴。由两核稿 (7)，这两个算子均保持 $\to_*$ 强环境收敛，极限记作 $\widehat N,\widehat{\mathcal J}$。相应于 $B_0$ 的通量仍取 $J_\varnothing$。

## 3　固定步的微观修正有强极限

取一般有界远端预测 $f=f_R$ 如两核稿第 4 节，$d_R=R\sum E(D_i f)^2\le C$。由该稿 (6)、(7)，对每个固定 $n\ge0$，
$$
 \begin{split}
 Z_{n,R}=\sqrt R\,\mathcal J D K^n f&\longrightarrow_* Z_n
                         =\widehat{\mathcal J}\widehat N^n 1,\\
 Y_R=\sqrt R\, J_\varnothing Df&\longrightarrow_* Y=\widehat J_\varnothing 1,\\
 R\langle f,A K^n f\rangle&=d_R b_n+o(1),\qquad b_n=\langle1,Z_n\rangle,\\
 R\langle f,B_0 f\rangle&=d_R b_*+o(1),\qquad b_*=\langle1,Y\rangle>0 .
 \end{split}                                                        \tag{6}
$$
最后的严格号取磁点替身即可。选这一族预测时 $d_R\ge c$。$b_n$ 非负且递减，由 $K$ 的谱得，令 $b_\infty=\lim b_n$。对于 $l\ge n$，(5) 给
$$
 \|Z_{n,R}-Z_{l,R}\|^2
 \le C R\langle f,A(K^n-K^l)^2 f\rangle
 \le C R\langle f,A(K^{2n}-K^{2l}) f\rangle .
$$
在磁点族上先取 $R\to\infty$，消去 $d_R$，得到
$$
        \|Z_n-Z_l\|^2\le C(b_{2n}-b_{2l}),\qquad Z_n\to Z_\infty .  \tag{7}
$$
这是下文需要的**强**收敛，无须假定环境有谱隙。不直接把固定 $n$ 的小量加到 $n$ 与 $R$ 同阶。

$a b_*/2\le b_\infty\le b_0$。下界可对固定 $n$ 用
$$
 R\langle K^n f,A K^n f\rangle
 \ge (a/2)R\langle K^n f,B_0 K^n f\rangle
 \ge (a/2)R\big(\langle f,B_0 f\rangle
             +2\langle K^nf-f,B_0 f\rangle\big).
$$
误差趋零，因为 $\|B_0 f\|\le C/R$，而 $\|K^n f-f\|\le C\sqrt{n/R}$。同样若 $A\le b'(I-T)$，有 $b_0\le b'b_*/2$，用 $I-T=B_0/2+(I-T)^2/2$。

## 4　物理时间由唯一的零方向定标

取 $g$ 满足 $\|g\|^2+R\langle g,B_0 g\rangle\le1$，令 $g_s=e^{-sL}g$。由[真面热浴 (5)](kineticwall.md)对 $s\ge1$，
$$
              \|g-g_s\|\le C\sqrt{s/R},\qquad
                    \sqrt R\,\|Dg_1\|\le C .                       \tag{8}
$$
因为 $(1-e^{-s x})^2\le C s x/(1+x)$，$x e^{-2x}\le C x/(1+x)$。这一步使得对偶测试允许任意二次向量。

按 $K$ 的非负压缩谱，
$$
     R\|A K^n f\|^2\le C(n+1)^{-1}R\langle f,A f\rangle
                                      \le C'/(n+1).
$$
因此把 $R\langle g,A K^n f\rangle$ 中的 $g$ 换为 $g_s$，代价至多 $C\sqrt{s/(n+1)}$。在 $R\langle g,B_0 f\rangle$ 中代价至多 $C\sqrt{s/R}$。平滑后，对任何常数 $z$，差恰为
$$
 \begin{split}
 R\langle g_s,A K^nf-zB_0 f\rangle
     &=\langle\sqrt R\,Dg_1,
                e^{-(s-1)\mathcal H}(Z_{n,R}-zY_R)\rangle .
 \end{split}                                                        \tag{9}
$$
用的是 [07 梯度稿 (3)][spin] 的精确交织。固定 $s,n$，右端由 (8) 和[两核稿 (8)](stairkernel.md)控制，上极限至多
$C\|e^{-(s-1)\widehat{\mathcal H}_U}(Z_n-zY)\|$。
先令 $n\to\infty$ 用 (7)，再令 $s\to\infty$，得到 $C\|\Pi(Z_\infty-zY)\|$，$\Pi$ 是到一维核的正交投影。

为识别投影，用 $g=f$，只需把测试球放大固定倍数。在 (9) 中分别取两项，由 (6) 及同样的误差估计，
$$
     \langle1,\Pi Z_\infty\rangle=b_\infty,\qquad
                 \langle1,\Pi Y\rangle=b_*.
$$
确实固定 $s,n$ 时右侧的梯度配对在磁点族上等于
$d_R\langle 1,e^{-s\widehat{\mathcal H}_U} Z_n\rangle+o(1)$，另项同理。除以 $d_R\ge c$ 后按上述顺序取极限。故 $\Pi Y\ne0$，取
$z=b_\infty/b_*$ 即使整个投影相消。结论为
$$
 \boxed{\quad
 \lim_{n\to\infty}\limsup_{R\to\infty}
 \sup_{\|g\|^2+R\langle g,B_0 g\rangle\le1}
     R|\langle g,A K^n f-zB_0 f\rangle|=0 .\quad}                    \tag{10}
$$
估计对所述预测一致，包括 $d_R$ 趋零的预测。磁点只用来确定环境常数。

## 5　从对偶误差到全部宏观时间

设 $\lambda>0$。将 $K^n f$ 放入方程
$(\lambda+RA)u=(\lambda+zRB_0)f$，由 (10) 和 $\|K^nf-f\|\le C\sqrt{n/R}$，在上述双重极限下残差在对偶球上趋零。由 (1) 的强制性，测试误差解自身即得
$$
       \|(\lambda+RA)^{-1}(\lambda+zRB_0)f-f\|\to0 .               \tag{11}
$$
左端无 $n$。余下给出通过到粗糙面读数的细节。对 (2) 的 $F$ 先加 $T^h$，$h=\lceil\delta R\rceil$，$\delta>0$ 固定。用
$$
   (\lambda+zRB_0)^{-1}T^h F
   =\frac1{\lambda+zR}\sum_{k\ge0}
       \left(\frac{zR}{\lambda+zR}\right)^k T^{h+2k}F .
$$
(11) 对每项预测一致，因为只要求最低高度。故两预解式在 $T^h F$ 上的差趋零。再由 $\|(I-T^h)u\|^2\le h\langle u,B_0u\rangle$、(1) 和自伴性，撤去 $T^h$ 的共同误差至多 $C_\lambda\sqrt{h/R}$。令 $\delta\downarrow0$。以预解式的线性组合一致逼近热函数，使用差商逼近预解式幂即可，正时间紧区间用有限网格。最后对 $0\le x\le1$ 比较 $x^{\lfloor tR\rfloor}$ 和 $e^{-tR(1-x)}$，同样比较 $x^{\lfloor 2ztR\rfloor}$ 和 $e^{-ztR(1-x^2)}$，误差一致 $O(1/R)$。得到 (2)，$v=2z$。对固定周期原点的任意片心，可将片心平移到一个固定周期胞内。

## 6　恢复一步 $T$ 和两重极限

若 $q>0$，用
$$
   Q_m(y)=1-\sum_{k=1}^m c_k(1-y)^k,\qquad
                 1-\sqrt{1-u}=\sum_{k\ge1}c_k u^k
$$
替换 $T$，$c_k>0$，$\sum c_k=1$。所得 $K_m$ 满足
$$
     0\le K_m-K\le\delta_m B_0,\qquad \delta_m=\sum_{k>m}c_k\to0 .
$$
由于 $c_1=1/2$，$I-K_m\ge (I-K)/2$。对两个这样相近的微观核 $K',K''$，若
$(1-\epsilon)A'\le A''\le(1+\epsilon)A'$，$A'=I-K'$，$A''=I-K''$，则固定 $n$ 的
$\langle f,A' (K')^n f\rangle$ 与相应双撇量相差至多
$C_n\epsilon\langle f,A'f\rangle$。展开差时，对每处 $A'-A''$ 用极化型界，左右是两种核各自的幂，其对应能量由非负压缩谱上盖。这证明了 (3) 的内极限对原 $K$ 也存在，其值记作 $v_n(K)$。$v_n$ 递减。

要对 $n\to\infty$ 一致比较，取几何平均
$$
 (1-r)\sum_{n\ge0}r^n A K^n
          =\frac{(1-r)A}{1-r+rA},\qquad 0<r<1 .
$$
这是 $A$ 的保序函数，输入乘 $1\pm\epsilon$ 后，输出在相应倍数范围内。各项除以 $\langle f,(I-T)f\rangle$ 后有共同上盖。先取 $R\to\infty$ 再取 $r\uparrow1$，得极限速度也有相同的相对误差。因此 $v(K_m)\to v(K)=\lim_n v_n(K)$，且保持 (1) 给的下盖和 $v_0(K)$ 给的上盖，后者由[位移稿](clockplane.md)就是 (3) 右端。

同时，$RA$ 与 $R(I-K_m)$ 的预解式在全部 $R$ 上算子范数差至多 $C_\lambda\delta_m$，直接以相对型界夹住两个预解式。按第 5 节的一致函数逼近通过至热函数，再取 $m\to\infty$，故 (2) 成立。对多时间矩，从最右往左逐段替换，已换完的右段是原模型上多个平面的乘积的预测。第 5 节对它的应用只用预留的最低高度，且要保留多面乘积，取所有片的共同水平盒，(11) 及其后的级数证明不变。这里联合矩要求固定个片均在同一 $O(R)$ 盒中，时间间隔在正紧区间中。

## 7　减速的原格下盖和高阶项

对互补重抽，用 $A_0=I-T$、$D=M_S-T$，$0\le D\le(1-c)A_0$。第 6 节的几何平均等于 $F_u(A)=uA/(u+A)$，$u=(1-r)/r$。写
$P=(u+A_0)^{-1/2}D(u+A_0)^{-1/2}$。由预解式恒等式，
$$
 \begin{split}
   F_u(A_0)-F_u(A_0-pD)
    &=u^2 (u+A_0)^{-1/2} pP(I-pP)^{-1}(u+A_0)^{-1/2}.
 \end{split}
$$
夹在两侧的中间项在 $pP$ 和 $pP/(1-p(1-c))$ 之间。在磁点预测 $f_R$ 上，固定 $u>0$，$u(u+A_0)^{-1}f_R$ 和 $f_R$ 的二次差范数为 $O_u(R^{-1})$，在 $D$ 配对中只付 $o_u(R^{-1})$。先让 $R$ 增大再令 $u\downarrow0$，得到
$$
        p d(S)\ \le\ 1-v(K)\ \le\ \frac{p d(S)}{1-p(1-c)} .         \tag{12}
$$
这给出 (4)。此外非线性项同号。确实对固定 $u,R$ 右侧矩阵公式在 $|p|<(1-c)^{-1}$ 上展开，减速的每一阶系数非负，以 $\langle f_R,A_0 f_R\rangle$ 归一后第 $k$ 阶至多 $(1-c)^k$。依次取极限时先抽系数逐项收敛，由实区间上的唯一极限确定全部系数，故
$$
             1-v(K)=p d(S)+\sum_{k\ge2} d_k p^k,
              \qquad 0\le d_k\le (1-c)^{k-1}d(S).
$$
本节没有断言互补情形 $d_2$ 总严格正。

**物理范围。** 以上可同时控制尺度 $R$ 上任意复杂的有界面片读数，且与 $T$ 的比较早于取标度极限。对分离剪切等需先换为远端有界预测，见[下一篇](stairtrace.md)。整个变化在同一二维面边际上进行。它改变法向单位，不改变平面上原有的全部相关。缺失的仍是把三向的共同改变在同一三维场中实现，或证明余下标量响应无迹。

[ordinary]: ../../20261211-ising-c4-07-radial-comparison/shell/ordinary.md
[spin]: ../../20261211-ising-c4-07-radial-comparison/shell/spin.md
