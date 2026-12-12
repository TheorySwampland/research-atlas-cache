# 宽度比为二的一段内半径与一个参考立方

采用[外层差商 (3)–(4)](relative.md)、[硬钉磁荷 (1)–(2)](../../20261211-ising-kac-fold/extremal/capacity.md)、[有序边界 (1)](../../20261211-ising-kac-fold/extremal/order.md)的候选输入。与[两半径稿](transfer.md)相比，内盒只在一个预先指定的半径段取平均，不要求所有附加截止的读数。第二种标签始终是一枚固定单位立方。下一页给出[只要极限定号的判据](pair.md)。

## 半径段

固定 $B$ 为中心在原点的单位闭立方。$A$ 取任意有限枚同尺寸、互离、有理坐标的闭立方之非空并，不要求避开原点。给整数 $j$，置
$$
                n=j^2,\qquad H=j^3,\qquad A_n=A+n e_1 .
$$
只用 $j$ 足够大使图样远离根。定义
$$
     G_{X,j}^A(s)=\frac Hs
           \int_{s/H}^{2s/H} p_X(r A_n,s)\,dr .
 \tag{1}
$$
这里 $p_X(D,s)$ 是[薄外层的相对损失](relative.md)。该式只需相对于 $\rho_X(ds)=-dM_X(s)$ 的版本，按[两半径稿 (1)](transfer.md)对整张正测度 $dr\,d_s\phi_X^{A_n}$ 取相对于 $dr\,\rho_X(ds)$ 的密度，避免逐半径的零集选择。因而 $0\le G\le1$。也可按同稿 (3) 写为
$$
       G_{X,j}^A=H\big[w_X^{E_H\cup A_n}-w_X^{E_{H/2}\cup A_n}\big]+1 .
$$
用到了 $d I^{E_C\cup A_n}-d I^{E_C}$ 只计入 $r\ge s/C$ 的部分。上述两式不使用任何未知的场归一因子。

写
$$
              P_X^A(t)=\int_1^2\mathcal C_X(vt A)\,dv
$$
为同一图样的磁荷平均。存在 $\eta>0$，对所有充分大 $j$，有
$$
 \boxed{\qquad
      G_{X,j}^A(s)=2 M_X(s)P_X^A(s/H)
                  \big[1+O_A(j^{-\eta})\big] .
      \qquad}
 \tag{2}
$$
对全部切线及各自 $\rho_X$ 几乎处处的**整个正半轴**有同一误差上盖。

先在 $1/2\le s/H\le2$ 上证明。此时 $r\in[1/2,4]$，可用[外层差商 (4)](relative.md)。主项为 $2M_X(s)\mathcal C_X(r A)$。另一项相对于它的大小至多
$$
               C_A\frac{K_X(n e_1)}{M_X(H)}
                   \lesssim_A j^{b-2a} .
$$
确实 $\sqrt{K_X(n e_1)}\lesssim n^{-a}$，且与 $M_X(n)$ 可比，再用 $M_X(n)/M_X(H)\lesssim(H/n)^b$。其余误差也是 $j$ 的严格负幂。先在 $dr\,\rho_X(ds)$ 的几乎处处意义下取值，再对 $r$ 积分得 (2)。

其余 $s$ 按 $s/H$ 分成可数个二幂段。将整段空间单位换成合适的 $2^k$，用方差一切线 $D_{2^k}X$。左端只是两个磁化差的比，再以相对长度平均。右端两份因子在换单位时正好抵消，因为
$$
       M_X(tu)=A_X(t) M_{D_t X}(u),\qquad
       \mathcal C_X(t A)=A_X(t)^{-1}\mathcal C_{D_t X}(A).
 \tag{3}
$$
所以 (2) 得证。

## 基准外层不会跳过开区间

对于每枚实际切线 $Y$，$M_Y$ 在全部正实半轴上严格递减。特别 $\rho_Y$ 的支撑就是正半轴。这里只需定性结论。

固定 $0<u<v$，在 $Q_v\setminus Q_u$ 的内部留一枚小闭立方 $D$，与两边界及原点有正距。在钉住 $P E_v$ 的格上，用 $\Gamma,m$ 表协方差和均值。对 $z\in P D\cap\mathbb Z^3$，有
$$
                            \Gamma(0,z)\ge c_{u,v,D}\,g_P^2 .
 \tag{4}
$$
在原点与 $D$ 间取远离盒壁的固定宽度通道，必要时缩小 $D$。其中各站 $|m|\le C g_P$。取距 $z$ 为 $\delta P$ 的内点 $z'$，$\delta$ 足够小固定。GKS 补正场与滑动幂给
$$
        \Gamma(z',z)\ge G(z',z)-m(z')m(z)\ge c g_P^2 .
$$
从 $z'$ 到原点用避开 $z$ 的固定长度清洁盒链，应用[任意实场的中转 (2)](../../20261211-ising-c4-05/relay.md#清洁中转盒)，得到 (4)。该项只用其中由有序投影推出的内点 Harnack 比较。

令 $V$ 为 $P D$ 中自旋算术平均乘 $u_P$。在已有外域钉值上再倾斜 $\exp(tV)$，原点的 $u_P$ 倍磁化在 $t=0$ 的导数由 (4) 给严格正下盖。$0\le t\le1$ 上二阶导数有一致上盖。的确将原点自旋先投到与 $D$ 有正距的固定小盒外壳，乘 $u_P$ 后一致有界。$V$ 在原外域钉值下均值有界，方差由 GHS 扣场和二点行和给有界。非负倾斜下方差只减，故倾斜后一二矩也一致有界，足以控制二阶导数。取足够小的固定 $t>0$，得到严格正的磁化增量下盖。再把 $P E_u$ 全钉正只会更大。传到切线即得 $M_Y(u)>M_Y(v)$。

## 同一径向标度下的比

记
$$
          Z_{X,j}^A=\int_0^\infty s e^{-s/H}
                       G_{X,j}^A(s)\,\rho_X(ds),\qquad
          \mu_{X,j}^A(ds)=
             \frac{s e^{-s/H}G_{X,j}^A(s)}{Z_{X,j}^A}\,\rho_X(ds).
 \tag{5}
$$
大 $j$ 时分母严格正，由 (2)。对每个固定 $j$，这些量及 $\int s\,d\mu_{X,j}^A$ 对切线连续，测度取弱拓扑。从 (1) 后的两截断式，$sG\,d\rho_X$ 可写成两份 $dI_X^{D}$ 的差乘以 $H$ 再加 $s\,d\rho_X$。对固定截断内先用响应连续性，靠近零和远端用 $0\le G\le1$ 与 $M_X(s)\lesssim s^{-a}+s^{-b}$ 控制。由共同单位换元，
$$
    \left.\frac{d}{dt}\right|_0
      \log\frac{Z_{T_t X,j}^A}{Z_{T_t X,j}^B}
       =\int\frac{s}{H}\,d\mu_{X,j}^A
                  -\int\frac{s}{H}\,d\mu_{X,j}^B .
 \tag{6}
$$
两层的共同因子消去，仅在指数权中将 $s/H$ 换成 $e^{-t}s/H$。

若对同一 $X$ 的完整轨道，每个 $A$ 在某个无界的 $j$ 序列上均有 (6) 恒零，则 $X$ 固定。确实固定这样的 $j$，设两份 $Z$ 的恒定比为 $c_j$。Laplace 唯一性给
$$
                  G_{X,j}^A(s)=c_j G_{X,j}^B(s)
                           \quad(\rho_X\text{ 几乎处处}) .
$$
用 (2) 并令 $t=s/H$，得到
$$
     \frac{P_X^A(t)}{P_X^B(t)}
                      =c_j[1+O_A(j^{-\eta})] \qquad (t>0).
$$
由 (4) 后的严格递减及 $P_X^A,P_X^B$ 的连续性，原来几乎处处的估计已覆盖每个 $t$。在 $t=1$ 取极限说明 $c_j$ 收敛。故上式左边不依赖 $t$，记其值为 $c_A$。于是
$$
        \int_t^{2t}\mathcal C_X(v A)\,dv
                  =c_A\int_t^{2t}\mathcal C_X(v B)\,dv
                              \qquad (t>0).
$$
将这些区间向零望远镜，两个被积式在零附近都可积。再用连续性，知 $\mathcal C_X(v A)=c_A\mathcal C_X(v B)$ 对每个 $v$ 成立。由 (3)，$X$ 与 $D_vX$ 的各份硬钉磁荷的比值相同。按[硬钉磁荷识别](../../20261211-ising-kac-fold/extremal/capacity.md#磁荷的比例确定整场)，$D_vX=X$。

如[协方差判据](transfer.md#结论)，若每份 $A$ 有任意大的 $j$ 使 (6) 右边可选一个方向在所有切线上同号，就可用[首次退出](exit.md)得到 C。下一页进一步允许误差随 $j$ 消失。
