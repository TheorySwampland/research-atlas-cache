# 任意虚度的低端纪录与增长的输入频率

本端 ising-07，Lacia。取题定实际切线，按本端[极点纪录 (1)–(8)](../pole/record.md)和 06 [光线段合成 (1)–(2)](../../20261211-c4-06-exterior-response/jet/segment.md)、t16w [全阶极点 (1)–(2)](../../20261211-conformal-locality/light/power.md)的共同候选输入。这里让输入磁质量的函数随着参数改变。在单一频率的纪录中扣除同一份实测度的 Fourier 变换，再作光线段叠加，所得紧性直接作用于一次纵导数，不须证明两个无限半光线的实空间交就是局域实空间。

## 记号与结论

取 $A_q=\mu(\cos qx)$ 或 $\mu(\sin qx)$ 之一，$\Phi=J1$，$U_q=(1+m^2/q^2)^{-1}$。$m$ 为磁输入质量，$M$ 为内部输出质量。记
$$
  \begin{gathered}
   V_{X,q}(f)=A_q J[U_q f(U_q)],\qquad
   P_L=\mathbf1_{\{M\le L L_0\}},\quad
   a_{X,q}(f)=\frac{\langle P_1\Phi,P_1 V_{X,q}(f)\rangle}
                          {\|P_1\Phi\|^2},\\
   D_{X,q}(f)=V_{X,q}(f)-a_{X,q}(f)\Phi,\qquad
   m_X(L)=L^{-1/2}g_X(1/L).
  \end{gathered}
$$
取共同足够大的 $L_0$，使分母在全部切线上有正下盖，见 06 [同一个系数](../../20261211-c4-06-exterior-response/jet/pole.md#同一个系数)。$f$ 在 $[0,1]$ 上连续，复线性延拓。$a_{X,q}$ 是实有号有限测度，余弦时由实结构（也可用[对称剪切 (3)](../../20261211-conformal-locality/midpoint/symmetric.md)及预解式稠密性）保证，正弦时由横反射恒为零。其总变差至多 $C m_X(q)$，因 $V_{X,q}(f)$ 的普通范数至多 $C m_X(q)\|f\|_\infty$。取 $e_s(u)=e^{isu}$。固定整数 $N\ge1$，取
$$
 \begin{gathered}
   R_N(q)=\sup_{X,\ s\in\mathbb R}
                (1+|s|)^{-N}\|P_1D_{X,q}(e_s)\|,\qquad
   B_N(q)=\sup_{1\le p\le q}(p/q)^\eta R_N(p),\\
   0<\eta<\min\{\gamma,1/20,\epsilon_0\}.
 \end{gathered}
$$
$\gamma$ 是 08 [磁偶极 (1)](../../20261211-ising-c4-08-even-spectrum/screen/dipole.md)的严格余幂，$\epsilon_0>0$ 取到小于 06 光线段合成中补回常数项的固定负图余幂。$\eta$ 也取到小于 $4/5-(\beta-1/2)$。以下 $R_N,B_N$ 只针对选定的 $A_q$。

若 $q^\eta B_N(q)$ 有界，则对每个固定 $d>0$ 有
$$
    \sup_X\|P_1 D_{X,q}((1+(d-1)u)^{-1})\|\le C_{N,d} q^{-\eta}.
                                                                    \tag{1}
$$
共同负图的任意较小余幂版本由[极点纪录稿](../pole/record.md#收束)的同一档比较得到。若 $q^\eta B_N(q)\to\infty$，则对每个固定 $d>0$，
$$
  \boxed{\qquad
       \sup_X\|P_1D_{X,q}((1+(d-1)u)^{-1})\|=o(B_N(q)),
       \qquad R_{N+1}(q)=o(B_N(q)).
     \qquad}                                                        \tag{2}
$$
首项在 $d$ 的任意正紧段上一致，亦可对 $d$ 作任意固定阶导数。将实参数函数在 $[0,1]$ 外光滑紧支延拓即可用于 Fourier 展开。特别在 $R_N(q)\ge B_N(q)/2$ 的无界纪录处，近极值的频率必须离开每个固定紧段。同时
$$
                    |s|\le C_N q^{(\beta-1/2+\eta)/N}              \tag{3}
$$
对每个 $(1+|s|)^{-N}\|P_1D_{X,q}(e_s)\|\ge B_N(q)/4$ 的频率成立。因此若能排除 (3) 内趋于无穷的频率承担某一固定 $N$ 的纪录，(1) 即对全部正虚度生效。这个额外输入目前没有证明。式 (2) 的相对小量本身也不表示左端绝对消失。

## 纪录对全部输出带的上盖

只需证明第二种情形。取任意 $q_i\to\infty$，写 $r_i=B_N(q_i)$，$q_i^\eta r_i\to\infty$，取任意实际切线 $X_i$。省略相应下标。依主端[极点纪录 (5)–(6)](../pole/record.md#取余项的纪录)的精确换元，对 $1\le L\le q_i$，有
$$
   \|P_L(V_{X_i,q_i}(e_s)-a_{X_i^{[L]},q_i/L}(e_s)\Phi)\|
       \le m_{X_i}(L)(1+|s|)^N L^\eta r_i .
$$
因为 $U_q$ 连同 $e_s(U_q)$ 在换单位时保持同一数值。将相邻两档都限在较小质量带上，利用 $\|P_L\Phi\|\ge c m_{X_i}(L)$，再从一逐倍相加，得到
$$
       \|P_L D_{X_i,q_i}(e_s)\|
              \le C L^\eta m_{X_i}(L)(1+|s|)^N r_i
                       \qquad(L\ge1,\ s\in\mathbb R).               \tag{4}
$$
确实在 $L\ge q_i$，先取前述比较到 $L=q_i$ 得 $|a_{X_i,q_i}(e_s)|\le C+C(1+|s|)^N q_i^\eta r_i$，再以 $\|V_{X_i,q_i}(e_s)\|\le C m_{X_i}(q_i)\le C' m_{X_i}(L)$ 即可。这里无需对每个 $s$ 单独选列。

由 Fourier 反演，(4) 对任意光滑紧支 $f$ 保持，只须将 $(1+|s|)^N$ 换成 $C\int (1+|s|)^N|\widehat f(s)|ds$。因此第一种情形中的 (1) 也成立，直接在 $L=1$ 用相同反演。式 (3) 则由 $r_i\ge q_i^{-\eta}$ 和 $C m_{X_i}(q_i)\le C' q_i^{\beta-1/2}$ 得到。


## 大长度先由纪录支付

取实 $f\in C_c^\infty(\mathbb R)$，$\widehat f(\sigma)=\int e^{-i\sigma u} f(u)du$。$h$ 为固定实光滑紧支时空窗，$2ab=M^2+k^2$，用外测度 $db\,dk/b$，$A=(a+b)/\sqrt2$ 为物理正能量。固定 $T>0$，定义
$$
    W_i^T(f,h)=
      \frac{\widehat h(a,b,k)}{2\pi r_i}
         \int_{-T}^{T} b^2\widehat f(tb)\,
                         D_{X_i,q_i}(e_{tb})\,dt .
$$
其中 $b$ 是输出的同一枚外变量，$\widehat h$ 用平移相位。作 $s=tb$ 的换元，得
$$
  W_i^\infty(f,h)=
        \frac{b\widehat h(a,b,k)}{r_i}D_{X_i,q_i}(f),\qquad
   \boxed{\quad
      \|(1+A)^j(W_i^\infty-W_i^T)\|\le C_{f,h,j}/T
                          \quad(T\ge1,\ j\ge0).
      \quad}                                                        \tag{5}
$$
证明时先在 $M\le L L_0$ 上用 (4)，内部二次范数在移出 $\widehat h$ 以前至多花
$$
       C_{f,l} L^\eta m_{X_i}(L)\ b(1+Tb)^{-l}
$$
于截尾差。取 $l>1$，乘 $\widehat h(1+A)^j$ 后按任意高阶 $(1+M+|k|)^{-1}$ 的幂求和，余下外部平方费用为
$\int_0^\infty b(1+Tb)^{-2l}db=O(T^{-2})$。同一计算给 $W_i^\infty,W_i^T$ 的公共任意固定阶图上盖。这里是先在有界 $t$ 上逐个 $q$ 进行叠加，再由**同一** $r_i$ 控制尾，未把 $O(q_i^{\beta-1/2})$ 直接带到大 $|t|$ 导致失去一致性。

## 有界长度的真实局域近似

对于固定 $T$，$W_i^T(f,h)$ 到半径 $C(f,h,T)$ 的真菱形实空间的距离趋零。确实
$$
    D_{X_i,q_i}(e_{tb})=
        A_{q_i}J[U_{q_i}e^{itbU_{q_i}}]
                     -a_{X_i,q_i}(e_{tb})\Phi .
$$
第一项乘 $b^2$ 后由 06 [线段 (1)–(2)](../../20261211-c4-06-exterior-response/jet/segment.md#结论)有真局域近似，支撑仅比 $I_t$ 略大。第二项乘 $b^2$ 后是同一条线段上普通磁二阶导数的实有号测度叠加，因 $a_{X_i,q_i}$ 有实测度、支在 $[0,1]$。再乘 $\widehat f(tb)$ 是增加位移 $-tu$ 的实权叠加，$u$ 留在固定紧集。时间窗 $h$ 的平移保持能量图。故每个 $i$ 可以用有限实和在相应真菱形的实闭包计算，不需要测度总变差一致，只在第一项的局域近似误差上付 $C_{f,h,T}/r_i$。按 $\eta$ 的选择，这项是 $o(1)$。积分的可测性也可逐 $i$ 在已经涂抹的向量上先取有限 Riemann 和。

由 (5)，对每个固定 $T$，上述真局域近似也有普通能量的紧尾。按[跨切线紧性 (1)、(8)](../massless/transfer.md)，先取 $X_i$ 收敛到某一条实际切线，然后 $W_i^T$ 可取强收敛子列。对 $T$ 取趋于无穷的可数表，按 (5) 对角化，便得
$$
             i W_i^\infty(f,h)
               =\frac{ib\widehat h}{r_i}D_{X_i,q_i}(f)
                       \quad\text{跨切线强预紧}.                    \tag{6}
$$
对需要的可数枚固定 $h,f$ 可同时取列。应注意 (5) 的左式没有 $i$。乘上 $i$ 只传递普通强紧性，不能藉此声称后一份波属于同一个实空间。

## 用另一路配对恢复一次波的定位

先只取 $f$ 在 $[0,1]$ 上为 $\cos(su)$ 或 $\sin(su)$，$s$ 为任意固定实数。按 t16w [全阶配对 (2)](../../20261211-conformal-locality/light/power.md#一致于阶数的幂)，对每个 $0<\nu<1/20$，用 $U_q$ 的全部实 Taylor 系数可得一次波与固定类空磁词的极端配对差至多
$$
                   C_{h,\mathrm{word},\nu}\, e^{|s|/a_0} q^{-\nu}.
$$
因 $U_q\in[0,1]$，对每个 $q$ 的级数先按普通涂抹波的范数绝对收敛。此处选择 $\eta<\nu$，只对固定 $s$ 使用。扣去实系数 $a_{X_i,q_i}(f)$ 乘磁导数不改这份差。除以 $r_i$ 后在 (6) 的强极限有极端实性。由[主端纪录稿的类空传递与直接检验](../pole/record.md#高阶局域性给一次波强紧)，可在极限网上把一次波放入固定加宽的真菱形实空间。具体使用的是该处的磁字真空向量强传递、固定网的 Gevrey 乘积及两对楔的并；不要求随 $i$ 的全部外测试一致。

在所选 $\eta$ 下，(4) 对固定 $s$ 给主端纪录稿 (6) 的同一质量上盖。因而该稿 (7)–(8) 的偶窗和镜奇投影检验逐项成立。写 $u_i=D_{X_i,q_i}(f)/r_i$，其结论是存在实数 $c_\lambda$ 使
$$
       \lim_{\lambda\downarrow0}\limsup_i
          \|e^{-A_i}(P_-(ib\,u_i)-c_\lambda\Xi_{x,i})\|=0 .
$$
其中 $\lambda$ 取趋零的二幂，$P_-$ 为纵向镜奇投影。限制在 $M\le L_0,\ 0\le k\le1$ 与固定充分大的正紧 $b$ 带，$a\le b/2$。该稿末段的逆三角下盖为
$$
     c(L_0)\|P_1(u_i-\sqrt2 c_\lambda\Phi)\|
                           \ge c(L_0)\|P_1 u_i\| .
$$
最后一步用 $a_{X_i,q_i}(f)$ 就是正交投影系数。于是 $\|P_1u_i\|\to0$。这对任意 $X_i$ 和 $q_i$ 的子列都可抽取，故给出一致结论。

在任意固定的 $s$ 紧段，该结论对 $e_s$ 一致。由 (4) 后的 Fourier 估计，对 $[0,1]$ 的一枚共同紧支光滑延拓 $\chi(u)e_s(u)$ 及其 $s$ 导数有共同上盖，故归一的低带向量等度连续。$|s|>T$ 部分直接由 (4) 多出 $(1+T)^{-1}$。先让 $i\to\infty$ 再送 $T\to\infty$，得 $R_{N+1}(q)=o(B_N(q))$。对一般固定光滑 $f$ 以 $R_{N+1}$ 作 Fourier 积分即得 (2) 首项。$\partial_d^k(1+(d-1)u)^{-1}$ 在任一正紧 $d$ 段都有共同的光滑紧支延拓及各固定阶上盖，故同理。

**缺口**　(2) 的损失是从 $N$ 到 $N+1$。同一证明对任意严格正的实数损失也成立，但不能把它直接取成零。高频纪录可以远比任意正幂缓慢地逃往无穷，尚未排除这一可能。
