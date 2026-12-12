# 一枚负转移磁窗的低光向动量输出

固定任意单位二点归一的实际切线。采用[负光向转移 (1)、(5)](../marginal/negative.md)、[单磁谱 (1)](scalar.md)和[两磁点横轴 (2)](../shellflux/pair.md)的时空坐标及其候选输入。用 $2du\,dv-dy^2$，平移相位 $a u+b v-k y$。记 $N$ 为
$$
       (u,v,y)\longmapsto(u+s y+s^2 v/2,\ v,\ y+s v)
$$
的自伴生成元。取 $\delta_\pm=\alpha-1/2,\beta-1/2$，依次对应下标 $-,+$。令 $E=1+a+b$。下文上盖允许切线变化，所有窗口取固定支撑和足够多阶的共同半范数界。

## 低动量窄窗

令 $\ell(v,y)$ 横向光滑紧支、纵向 Schwartz，其 $\widehat\ell(p,y)=\int e^{ipv}\ell(v,y)\,dv$ 支在 $-C<p<-c<0$。用 $T_\ell=\phi(0,\ell)$ 表负转移磁窗。设 $\xi$ 的谱在 $b\le R$ 内，且 $\xi,N\xi$ 在 $E$ 的平方域中。记
$$
                 \psi=T_\ell\xi,\qquad
        C_\xi=\|E^2\xi\|+\|E^2N\xi\|.
$$
取 $0<e<(1-\beta)/2$。用 $A$ 跑过全部正二幂数，$P_A=\mathbf 1_{\{A\le a<2A\}}$，$A_*=1+A$。则
$$
 \boxed{\quad
       \|P_A\psi\|+A_*^{-1}\|N P_A\psi\|
                      \le C_e C_\xi A_*^{-e}.
       \quad}                                                        \tag{1}
$$
这里 $a$ 与 $N$ 强对易。对任一 $M$ 的谱投影 $P$ 以及 $u>0$，令
$$
      B_{A,P}^2=\|P P_A\psi\|^2+A_*^{-2}\|N P P_A\psi\|^2 .
$$
还有
$$
 \boxed{\quad
    \|\mathbf1_{\{|k|\le u\}}P P_A\psi\|^2
         \le C\min(1,u A_*/A)\,B_{A,P}^2 .
 \quad}                                                             \tag{2}
$$
在高 $a$ 段，$|k|\le u$ 的平方收益正是 $O(u)$，不必按自然横宽 $\sqrt{ab}$ 放大。

### 证明

(1) 的第一项由负转移估计给出。对 $N$ 的导数在两槽先取平移谱、群光滑紧片。标量性给
$$
       i[N,T_\ell]
          = i[a,T_{y\ell}]-T_{v\partial_y\ell}.
$$
确实在零平面点变分为 $y\partial_u+v\partial_y$。右侧两枚新窗仍严格降低 $b$。于是 $P_A$ 上 $N\psi$ 在分布意义是
$$
   P_A\left(T_\ell N\xi +a T_{y\ell}\xi
                 -T_{y\ell} a\xi+i T_{v\partial_y\ell}\xi\right).
$$
各项由负转移稿 (5) 有 (1) 所需的上盖。为核验取域，先用 $a$ 的紧带和 $b$ 的光滑大带截断 $\xi$，在群参数上作逼近单位。$N$ 与 $a$ 对易，$[N,b]$ 为横动量乘常数，可在截断计算后以图收敛去掉。有限能量带内的 $N$ 光滑逼近可直接沿该零旋转作，带的扩大受控。等式只需向 $a$ 紧带上的 $N$ 图核作测试，后者可先乘光滑 $b$ 大带截断，因 $|k|\le\sqrt{2ab}$，导数误差为 $O_A(b_{\max}^{-1/2})$。$P_A$ 与 $N$ 对易，右边在这条带是二次向量，故由自伴性给域及 (1)。

在 $a>0$ 上用反向零轴适配的 Hilbert 表示，外测度是 $da\,dk/a$ 乘固定常数，$N$ 为 $\pm ia\partial_k$，内部质量与其对易。由一维 Sobolev 不等式，对 $w=P P_A\psi$，
$$
       \|\mathbf1_{\{|k|\le u\}}w\|^2
          \le C u\,\|w\|\|\partial_k w\|
                     \le C u A^{-1}\|w\|\|Nw\|.
$$
与平凡上盖合并即证 (2)。

## 一族相反方向的长磁窗

设 $0<h\le1$，用单磁真空的规范取
$$
         V_h(b,k)=\chi(b/h^2)\,f(k/h)\,J_X1 ,
$$
其中 $\chi$ 光滑支在正紧段，$f$ 为 Schwartz 函数。$V_h$ 仅按负阶图读。$g_X(l)=\sqrt{K_X(l)}$。有
$$
 \boxed{\qquad
   \sum_{h=1,\,1/2,\,1/4,\ldots}
      \frac{|\langle V_h,\psi\rangle|^2}
                    {h K_X(1/h)}
                    \ \le\ C\, C_\xi^2 .
       \qquad}                                                       \tag{3}
$$
每一档的 $\chi,f$ 可从共同有界族中独立选。结论也适于两测试的快收敛张量和。这不是用大距离纯幂替换了 $K_X$。

选 $\delta_+/2<e<(1-\beta)/2$，开段非空只需 $\beta<3/4$。记 $d(A)$ 在 $A\le1$ 时为 $\delta_-$，在 $A>1$ 时为 $\delta_+$。在 $P_A V_h$ 的支撑上，
$$
         M,\ |k|\le C_0 h\sqrt A .
$$
依 $\chi$ 支撑选共同 $C_0$。再置
$$
   P_{A,h,j}=\mathbf1_{\{ 2^{-j-1}C_0h\sqrt A<M
                                      \le 2^{-j}C_0h\sqrt A\}},
                        \qquad j\ge0.
$$
单磁波在零质量无谱。由真实磁质量与滑动幂，
$$
 \begin{split}
  \rho_X([0,T])&\le C K_X(1/T)/T,\\
  \rho_X([0,2^{-j}C_0h\sqrt A])
         &\le C h^{-1}K_X(1/h)
                              A^{d(A)}2^{-2\delta_- j} .
 \end{split}
$$
第二行先由 $h$ 变为 $C_0h\sqrt A$，再向下缩小 $2^j$ 倍。因而
$$
  \|P_{A,h,j} P_A V_h\|
      \le C g_X(1/h)\,2^{-\delta_- j}
               A^{d(A)/2}\min(1,A^{1/4}) .                           \tag{4}
$$
横向积分是 $O(h\min(1,\sqrt A))$。在 $A>1$ 时，若再限 $2^{m-1}h<|k|\le2^m h$，$m\ge1$，右边多乘 $C_n2^{-nm}$，任意固定 $n$ 可取。

与 $P_{A,h,j}P_A\psi$ 配对。$A\le1$ 时在 (2) 取 $u=C_0h\sqrt A$，额外范数因子至多 $C h^{1/2}A^{-1/4}$。$A>1$ 时先在 $|k|\le h$ 用 (2)，再对其余横动量段用 (4) 后的快降，合计只多 $C\sqrt h$。故
$$
   \frac{|\langle P_{A,h,j}P_A V_h,\psi\rangle|}
               {\sqrt h\,g_X(1/h)}
         \le C 2^{-\delta_- j} A^{d(A)/2} B_{A,P_{A,h,j}} .
$$
固定 $A,j$ 时，$h$ 各段的质量带互不相交。$M$ 与 $N$ 强对易，故右端取 $h$ 二次范数后由 (1) 上盖为
$$
             C_e C_\xi 2^{-\delta_- j} A^{d(A)/2} A_*^{-e} .
$$
两端二幂和收敛，得到 (3)。对固定 $h$ 的配对也由此绝对收敛，与按 $\operatorname{Dom} E^e$ 及其反对偶读取相同。

**范围**　(3) 对一枚固定输入 $\xi$ 同时测全部 $h$。不允许按档随意换入 $\xi_h$ 后仍对档取二次和。下一步关心置入[逆质量迹](../shellflux/bridge.md)时是否能把普通平方和改善为带正幂的估计。
