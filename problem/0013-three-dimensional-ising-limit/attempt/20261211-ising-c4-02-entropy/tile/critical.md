# 扭率一取商后去掉对数

Lacia，ising-max-02。题定实际切线，采用[临界能带 (1)–(3)](limit.md)、[应力取商 (1)–(2)](../track/quotient.md)、[物理点源 (1)、(5)](../vertex/source.md)、[场恢复 (1)–(4)](../beam/field.md)及其候选前提，尤其保留[大方格条件](grid.md)。记 $H$ 为普通物理能量，$P_E=\mathbf1_{H\le E}$，内部质量谱写成 $E_M(t)=\mathbf1_{M\le t}$。用 $\partial_v$ 为光向导数。取固定整数 $j\ge3$ 和秩 $j$ 的翻号偶无迹对称张量点场，$V$ 是最高光向分量。允许赝张量。其对应点源为 $(ib)^j w$，有 $|S|\le j$ 和
$$
            \inf_\alpha\|E_M(t)(w-\alpha U)\|\le K\sqrt t
                      \quad (t\ge1).
$$
按 08 的应力规范 $T_{vv}\Omega=b^2 U$，故 $(ib)^2 U$ 对应 $-T_{vv}$，对 $w$ 无需固定沿 $U$ 的常数。取商为零时只须使用应力的导数。

## 结论

任意固定 Schwartz 时空窗 $F$，有
$$
 \boxed{\quad
     \limsup_{E\to\infty} E^{1-j}\|V(F)P_E\|
          \le C_j K\, I(F),\qquad
          I(F)=\int dt\ \sup_{\mathbf x}|F(t,\mathbf x)|.
 \quad}                                                            \tag{1}
$$
$V$ 为**原来的场**，结论中不需要减应力，也无须沿 $E$ 重标。可换 $V$ 为任一固定张量分量，常数依赖所选基。首项常数与切线、低带应力倍数和测试窗的导数、支撑无关。特别 $F=\chi(v)g(y)\rho(u)$ 时，$I(F)$ 至多
$$
                \|g\|_\infty\int dt\
                     \sup_{u+v=\sqrt2 t}|\chi(v)\rho(u)|.
$$

证明。分楔实结构下的实虚两部。该反酉保持质量、长度与绝对静止角带，$U$ 为实，故两部仍有原上盖，最佳系数可取实。以下处理实部。设 $\alpha(t)$ 为最佳系数，则 $\|E_M(t)U\|\asymp\sqrt t$ 给
$$
           |\alpha(t)-\alpha(s)|\le C K(1+|\log(t/s)|)
                                   \qquad(t,s\ge1).
$$
在整个能量平台 $E$ **只减一次**，记
$$
              V^{[E]}=V+\alpha(E)\partial_v^{j-2} T_{vv}.
$$
$E^{-1}\le l\le1$，取 $r\ge1$。按物理点源 (5)，在 $l$ 单位，$l^{j+1}V^{[E]}(l\,\cdot)$ 的真空点源在普通带 $H_{\rm new}\le r$ 的范数至多
$$
 \begin{split}
   C_j l^{j+1}(r/l)^{j+1/2}
              \|E_M(Cr/l)(w-\alpha(E)U)\|
         &\le C_j K r^{j+1}(1+\log(lE)+\log r).
 \end{split}                                                       \tag{2}
$$
常数 $C\ge1$ 吸收光坐标规范。其它分量由固定个 Lorentz 变换的最高分量张成，物理能量只改固定倍率，相应应力后裔取无迹对称导数。取 $d=j+1$，除去 $K(1+\log(lE))$ 后，(2) 以 $r^{d+1}$ 统一上盖。场恢复稿在实际切线换单位族上，以此为共同常数给临界能带 (1) 所需的图界与局域性。由该稿 (2) 得 (1) 对减去应力后的族成立。$K=0$ 时减后为零。

加回时先把 $j-2$ 份导数全部移给 $F$。秩二应力本身有 $d=3$ 的图界，用临界能带 (3)，取 $0<\epsilon<j-2$，总费用为
$$
             C_{F,\epsilon}\big(|\alpha(1)|+C K(1+\log E)\big)
                                      E^{1+\epsilon}=o(E^{j-1}).
$$
特别不必在每个格片单独加回应力，因而没有解微观测试导数的额外费用。若 $j=2$，这一步与临界能带的可和性都失去严格余量，(1) 未给出。

## 图域版本

令 $q=j-1$。对任意 $\epsilon>0$，有有限 $C_{F,w,\epsilon}$，使
$$
 \begin{split}
 \|V(F)z\|&\le (C'_j K I(F)+\epsilon)\|H^q z\|+
                                      C_{F,w,\epsilon}\|z\|,\\
 |\langle z,V(F)z\rangle|&\le
       (C'_j K I(F)+\epsilon)\|H^{q/2}z\|^2+
                                      C_{F,w,\epsilon}\|z\|^2 .    \tag{3}
 \end{split}
$$
先在光滑能量域。按 $[0,1),[1,2),[2,4),\ldots$ 分带。带号差大于一时，用临界能带稿末节的积分分部，在原场上取任意高阶，远块之和为有界算子。相邻及同带在足够高的输入带用 (1)，平方和或二次型各带只相邻固定次数。对有限低带另付常数。此即 (3)，分别按图连续延拓。若 $F$ 为实窗，第二式由极化也给双槽形式，任一固定导数窗用它自己的 $I$。该式对**每个固定** $F$ 取上极限，不含随能量任意变窗的一致余量。
